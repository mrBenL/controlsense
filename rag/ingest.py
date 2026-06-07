"""
ControlSense — Document Ingestion Pipeline v2
Format-specific extraction for maximum chunking precision.

Each format has a purpose-built extractor:
  DOCX — structure-aware, paragraph-level, heading context preserved
  PDF  — font-metadata-aware, block-level, section reconstruction
  TXT  — linguistic boundary detection, numbered requirement preservation

All formats produce chunks with consistent metadata:
  source, section_path, chunk_idx, doc_type, word_count

Run from project root:
    python3 rag/ingest.py
    python3 rag/ingest.py --clear   (wipe store first)
"""

import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from rag import (
    EMBEDDING_MODEL, COLLECTION_NAME, CHROMA_DIR,
    DOCS_DIR, CHUNK_OVERLAP, SUPPORTED_EXTENSIONS,
)

# Per-format chunk size calibration
CHUNK_SIZE = {".docx": 150, ".pdf": 200, ".txt": 250}
DEFAULT_CHUNK_SIZE = 200
MIN_CHUNK_WORDS = 8

CONTROL_SIGNALS = [
    "shall", "must", "is required", "are required",
    "is prohibited", "are prohibited", "will be",
]


def get_collection(persist_dir=CHROMA_DIR):
    import chromadb
    from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
    client = chromadb.PersistentClient(path=persist_dir)
    ef = SentenceTransformerEmbeddingFunction(model_name=EMBEDDING_MODEL)
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )


def is_control_statement(text):
    lower = text.lower()
    return any(kw in lower for kw in CONTROL_SIGNALS)


def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()


def chunk_id(source, text):
    return hashlib.md5(f"{source}::{text[:150]}".encode(), usedforsecurity=False).hexdigest()  # nosec B303  (non-cryptographic chunk ID)


def split_into_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
    return [p.strip() for p in parts if p.strip()]


def word_count(text):
    return len(text.split())


def merge_short_paragraphs(paras, min_words=12):
    merged, carry = [], ""
    for p in paras:
        if carry:
            p = carry + " " + p
            carry = ""
        if word_count(p) < min_words:
            carry = p
        else:
            merged.append(p)
    if carry:
        if merged:
            merged[-1] = merged[-1] + " " + carry
        else:
            merged.append(carry)
    return merged


def split_long_paragraph(text, max_words, overlap_words=CHUNK_OVERLAP):
    if word_count(text) <= max_words:
        return [text]
    sentences = split_into_sentences(text)
    chunks, current_words = [], []
    for sentence in sentences:
        s_words = sentence.split()
        if current_words and len(current_words) + len(s_words) > max_words:
            chunks.append(" ".join(current_words))
            current_words = current_words[-overlap_words:] + s_words
        else:
            current_words.extend(s_words)
    if current_words:
        chunks.append(" ".join(current_words))
    return chunks


def build_chunk_dicts(paragraphs, source, section_path, max_words):
    merged = merge_short_paragraphs(paragraphs, min_words=12)
    chunks, idx = [], 0
    for para in merged:
        para = clean_text(para)
        if not para or word_count(para) < MIN_CHUNK_WORDS:
            continue
        if is_control_statement(para) and word_count(para) <= max_words * 2:
            chunks.append({"text": para, "source": source, "section_path": section_path,
                           "chunk_idx": idx, "doc_type": Path(source).suffix.lower().lstrip("."),
                           "is_control": True})
            idx += 1
        else:
            for part in split_long_paragraph(para, max_words):
                if word_count(part) >= MIN_CHUNK_WORDS:
                    chunks.append({"text": part, "source": source, "section_path": section_path,
                                   "chunk_idx": idx, "doc_type": Path(source).suffix.lower().lstrip("."),
                                   "is_control": is_control_statement(part)})
                    idx += 1
    return chunks


def extract_docx(path):
    from docx import Document
    doc = Document(str(path))
    source = path.name
    max_words = CHUNK_SIZE[".docx"]
    H1 = {"Heading 1", "Heading1", "Title", "heading 1"}
    H2 = {"Heading 2", "Heading2", "heading 2"}
    H3 = {"Heading 3", "Heading3", "heading 3"}
    h1 = h2 = h3 = ""
    all_chunks = []

    def sec_path():
        return " > ".join(p for p in [h1, h2, h3] if p) or "Document"

    def with_ctx(text):
        sp = sec_path()
        return f"[{sp}] {text}" if sp != "Document" else text

    for para in doc.paragraphs:
        raw = para.text.strip()
        if not raw:
            continue
        style = para.style.name if para.style else "Normal"
        if style in H1:
            h1, h2, h3 = raw, "", ""
            all_chunks.append({"text": raw, "source": source, "section_path": raw,
                                "chunk_idx": len(all_chunks), "doc_type": "docx", "is_control": False})
        elif style in H2:
            h2, h3 = raw, ""
            all_chunks.append({"text": with_ctx(raw), "source": source, "section_path": sec_path(),
                                "chunk_idx": len(all_chunks), "doc_type": "docx", "is_control": False})
        elif style in H3:
            h3 = raw
            all_chunks.append({"text": with_ctx(raw), "source": source, "section_path": sec_path(),
                                "chunk_idx": len(all_chunks), "doc_type": "docx", "is_control": False})
        else:
            for c in build_chunk_dicts([with_ctx(raw)], source, sec_path(), max_words):
                c["chunk_idx"] = len(all_chunks)
                all_chunks.append(c)

    # Table extraction
    prev = ""
    for ti, table in enumerate(doc.tables):
        for row in table.rows:
            cells = [clean_text(cell.text) for cell in row.cells if clean_text(cell.text)]
            if not cells:
                continue
            row_text = " | ".join(cells)
            if row_text == prev or word_count(row_text) < MIN_CHUNK_WORDS:
                prev = row_text
                continue
            prev = row_text
            all_chunks.append({"text": f"[Table {ti+1}] {row_text}", "source": source,
                                "section_path": f"Table {ti+1}", "chunk_idx": len(all_chunks),
                                "doc_type": "docx", "is_control": is_control_statement(row_text)})
    return all_chunks


def extract_pdf(path):
    import fitz
    doc = fitz.open(str(path))
    source = path.name
    max_words = CHUNK_SIZE[".pdf"]
    all_chunks = []

    # Determine font size thresholds
    font_sizes = []
    for page in doc:
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    sz = span.get("size", 0)
                    if sz > 0:
                        font_sizes.append(sz)

    if not font_sizes:
        doc.close()
        return []

    font_sizes.sort()
    median = font_sizes[len(font_sizes) // 2]
    h1_thresh = median * 1.4
    h2_thresh = median * 1.15
    h1 = h2 = ""

    def sec_path():
        return " > ".join(p for p in [h1, h2] if p) or "Document"

    for page in doc:
        blocks = page.get_text("dict")["blocks"]
        blocks.sort(key=lambda b: (round(b.get("bbox", [0])[1] / 20), b.get("bbox", [0])[0]))
        pending = []
        cur_sec = sec_path()

        for block in blocks:
            if block.get("type") != 0:
                continue
            lines_text, max_sz = [], 0.0
            for line in block.get("lines", []):
                parts, line_sz = [], 0.0
                for span in line.get("spans", []):
                    t = clean_text(span.get("text", ""))
                    if t:
                        parts.append(t)
                    sz = span.get("size", 0)
                    if sz > line_sz:
                        line_sz = sz
                lt = " ".join(parts).strip()
                if lt:
                    lines_text.append(lt)
                if line_sz > max_sz:
                    max_sz = line_sz

            block_text = " ".join(lines_text).strip()
            if not block_text or word_count(block_text) < 2:
                continue

            if max_sz >= h1_thresh and word_count(block_text) < 15:
                if pending:
                    for c in build_chunk_dicts(pending, source, cur_sec, max_words):
                        c["chunk_idx"] = len(all_chunks)
                        all_chunks.append(c)
                    pending = []
                h1, h2 = block_text, ""
                cur_sec = sec_path()
                all_chunks.append({"text": block_text, "source": source, "section_path": cur_sec,
                                    "chunk_idx": len(all_chunks), "doc_type": "pdf", "is_control": False})
            elif max_sz >= h2_thresh and word_count(block_text) < 20:
                if pending:
                    for c in build_chunk_dicts(pending, source, cur_sec, max_words):
                        c["chunk_idx"] = len(all_chunks)
                        all_chunks.append(c)
                    pending = []
                h2 = block_text
                cur_sec = sec_path()
                all_chunks.append({"text": f"[{cur_sec}] {block_text}", "source": source,
                                    "section_path": cur_sec, "chunk_idx": len(all_chunks),
                                    "doc_type": "pdf", "is_control": False})
            else:
                pref = f"[{cur_sec}] {block_text}" if cur_sec != "Document" else block_text
                pending.append(pref)

        if pending:
            for c in build_chunk_dicts(pending, source, cur_sec, max_words):
                c["chunk_idx"] = len(all_chunks)
                all_chunks.append(c)

    doc.close()
    return all_chunks


def extract_txt(path):
    source = path.name
    max_words = CHUNK_SIZE[".txt"]
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")

    HEADING_PATTERNS = [
        re.compile(r"^[A-Z][A-Z\s]{4,}$"),
        re.compile(r"^\d+\.\s+[A-Z].{3,}$"),
        re.compile(r"^\d+\.\d+\s+[A-Z].{3,}$"),
        re.compile(r"^[A-Z].{3,}:$"),
        re.compile(r"^#{1,3}\s+.+$"),
    ]
    NUMBERED_REQ = re.compile(r"^[\d]+[.\d]*[a-z]?\s+")

    def is_heading(line):
        line = line.strip()
        if len(line) < 3 or len(line) > 120:
            return False
        return any(p.match(line) for p in HEADING_PATTERNS)

    raw_paras = [p.strip() for p in re.split(r"\n\n+", raw) if p.strip()]
    h1 = h2 = ""
    all_chunks = []

    def sec_path():
        return " > ".join(p for p in [h1, h2] if p) or "Document"

    def flush(paras, section):
        for c in build_chunk_dicts(paras, source, section, max_words):
            c["chunk_idx"] = len(all_chunks)
            all_chunks.append(c)

    pending = []
    cur_sec = "Document"

    for raw_para in raw_paras:
        lines = [l.strip() for l in raw_para.split("\n") if l.strip()]
        if not lines:
            continue

        if len(lines) == 1:
            line = lines[0]
            if is_heading(line):
                if pending:
                    flush(pending, cur_sec)
                    pending = []
                if line.isupper() or line.startswith("#"):
                    h1 = re.sub(r"^#+\s*", "", line)
                    h2 = ""
                else:
                    h2 = line
                cur_sec = sec_path()
                all_chunks.append({"text": line, "source": source, "section_path": cur_sec,
                                    "chunk_idx": len(all_chunks), "doc_type": "txt", "is_control": False})
                continue
            elif NUMBERED_REQ.match(line) and is_control_statement(line):
                if pending:
                    flush(pending, cur_sec)
                    pending = []
                pref = f"[{cur_sec}] {line}" if cur_sec != "Document" else line
                all_chunks.append({"text": pref, "source": source, "section_path": cur_sec,
                                    "chunk_idx": len(all_chunks), "doc_type": "txt", "is_control": True})
                continue

        para_text = " ".join(lines)
        pref = f"[{cur_sec}] {para_text}" if cur_sec != "Document" else para_text
        pending.append(pref)

    if pending:
        flush(pending, cur_sec)

    return all_chunks


EXTRACTORS = {".docx": extract_docx, ".pdf": extract_pdf, ".txt": extract_txt}


def ingest_file(path, collection):
    ext = path.suffix.lower()
    extractor = EXTRACTORS.get(ext)
    if not extractor:
        return 0, "unsupported"
    chunks = extractor(path)
    if not chunks:
        return 0, ext.lstrip(".")
    ids, documents, metadatas = [], [], []
    for chunk in chunks:
        text = chunk.get("text", "").strip()
        if not text or word_count(text) < MIN_CHUNK_WORDS:
            continue
        ids.append(chunk_id(path.name, text))
        documents.append(text)
        metadatas.append({
            "source":        chunk.get("source", path.name),
            "section_path":  chunk.get("section_path", ""),
            "chunk_idx":     chunk.get("chunk_idx", 0),
            "location":      chunk.get("chunk_idx", 0),
            "location_type": "chunk",
            "doc_type":      chunk.get("doc_type", ext.lstrip(".")),
            "is_control":    str(chunk.get("is_control", False)),
        })
    if ids:
        collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    return len(ids), ext.lstrip(".")


def ingest_documents(docs_dir=DOCS_DIR, persist_dir=CHROMA_DIR, verbose=True):
    docs_path = Path(docs_dir)
    if not docs_path.exists():
        docs_path.mkdir(parents=True, exist_ok=True)
        if verbose:
            print(f"  Created: {docs_dir}/")
        return {"files": 0, "chunks": 0, "errors": []}

    files = sorted([f for f in docs_path.iterdir()
                    if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS])
    if not files:
        if verbose:
            print(f"  No supported files in {docs_dir}/")
        return {"files": 0, "chunks": 0, "errors": []}

    if verbose:
        print(f"  Embedding model : {EMBEDDING_MODEL}")
        print(f"  Chunk sizes     : DOCX={CHUNK_SIZE['.docx']}w  PDF={CHUNK_SIZE['.pdf']}w  TXT={CHUNK_SIZE['.txt']}w")
        print()

    collection = get_collection(persist_dir)
    total_chunks, errors = 0, []

    for file in files:
        try:
            n, fmt = ingest_file(file, collection)
            total_chunks += n
            if verbose:
                print(f"  \u2713  {file.name:<50} {n:>4} chunks  [{fmt}]")
        except Exception as ex:
            errors.append(f"{file.name}: {ex}")
            if verbose:
                print(f"  \u2717  {file.name:<50} ERROR: {ex}")

    if verbose:
        print(f"\n  {chr(8212)*56}")
        print(f"  Files  : {len(files)-len(errors)} ingested, {len(errors)} errors")
        print(f"  Chunks : {total_chunks} new/updated")
        print(f"  Total in store : {collection.count()} chunks")
        print()

    return {"files": len(files)-len(errors), "chunks": total_chunks, "errors": errors}


def clear_store(persist_dir=CHROMA_DIR):
    import chromadb
    client = chromadb.PersistentClient(path=persist_dir)
    try:
        client.delete_collection(COLLECTION_NAME)
        print(f"  \u2713  Cleared: {COLLECTION_NAME}")
    except Exception:
        print("  Collection already empty.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="ControlSense document ingestion v2")
    parser.add_argument("--clear", action="store_true", help="Clear store first")
    parser.add_argument("--docs", default=DOCS_DIR)
    args = parser.parse_args()
    print("\n  ControlSense \u2014 Document Ingestion v2")
    print("  " + "\u2500" * 56)
    print(f"  Format-specific extractors: DOCX | PDF | TXT\n")
    if args.clear:
        clear_store()
        print()
    ingest_documents(docs_dir=args.docs)
