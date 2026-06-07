"""
ControlSense — ChromaDB Retriever
Semantic search over ingested organizational documents.
Returns relevant policy chunks to inject as context before model inference.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from rag import (
    EMBEDDING_MODEL, COLLECTION_NAME, CHROMA_DIR,
    N_RETRIEVAL, DISTANCE_THRESHOLD,
)


class ControlSenseRetriever:
    """
    Wraps a ChromaDB collection for semantic search over org policy documents.

    Usage:
        retriever = ControlSenseRetriever()
        chunks = retriever.search("privileged access quarterly review")
        context = retriever.format_context(chunks)
    """

    def __init__(self, persist_dir: str = CHROMA_DIR):
        self.persist_dir = persist_dir
        self._collection = None

    # ── Collection (lazy init) ─────────────────────────────────────────────────

    @property
    def collection(self):
        if self._collection is None:
            import chromadb
            from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

            client = chromadb.PersistentClient(path=self.persist_dir)
            ef = SentenceTransformerEmbeddingFunction(model_name=EMBEDDING_MODEL)
            self._collection = client.get_or_create_collection(
                name=COLLECTION_NAME,
                embedding_function=ef,
                metadata={"hnsw:space": "cosine"},
            )
        return self._collection

    # ── Status ─────────────────────────────────────────────────────────────────

    def has_documents(self) -> bool:
        """True if at least one document chunk has been ingested."""
        try:
            return self.collection.count() > 0
        except Exception:
            return False

    def document_count(self) -> int:
        """Total number of chunks in the store."""
        try:
            return self.collection.count()
        except Exception:
            return 0

    def source_list(self) -> list[str]:
        """List of distinct source document names in the store."""
        try:
            results = self.collection.get(include=["metadatas"])
            seen = set()
            sources = []
            for meta in results["metadatas"]:
                src = meta.get("source", "unknown")
                if src not in seen:
                    seen.add(src)
                    sources.append(src)
            return sorted(sources)
        except Exception:
            return []

    # ── Search ─────────────────────────────────────────────────────────────────

    def search(
        self,
        query: str,
        n_results: int = N_RETRIEVAL,
        threshold: float = DISTANCE_THRESHOLD,
    ) -> list[dict]:
        """
        Search for document chunks semantically relevant to the query.

        Args:
            query:     The search query (typically the control statement text).
            n_results: Maximum number of chunks to return.
            threshold: Maximum cosine distance to include (0=identical, 1=unrelated).
                       Lower = stricter filtering.

        Returns:
            List of dicts: {text, source, location, location_type, distance}
            Sorted by relevance (lowest distance first).
        """
        if not self.has_documents():
            return []

        actual_n = min(n_results, self.document_count())
        if actual_n == 0:
            return []

        results = self.collection.query(
            query_texts=[query],
            n_results=actual_n,
            include=["documents", "metadatas", "distances"],
        )

        chunks = []
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            if dist <= threshold:
                chunks.append({
                    "text": doc,
                    "source": meta.get("source", "unknown"),
                    "location": meta.get("location", 1),
                    "location_type": meta.get("location_type", "section"),
                    "distance": round(float(dist), 4),
                    "relevance": round(1.0 - float(dist), 4),
                })

        # Sort by relevance descending (most relevant first)
        chunks.sort(key=lambda x: x["distance"])
        return chunks

    # ── Formatting ─────────────────────────────────────────────────────────────

    def format_context(self, chunks: list[dict]) -> str:
        """
        Format retrieved chunks into a structured context block
        suitable for injection into the model prompt.
        """
        if not chunks:
            return ""

        lines = [
            "Organizational context retrieved from your policy library:",
            "",
        ]

        for chunk in chunks:
            source = chunk["source"]
            loc = chunk["location"]
            loc_type = chunk["location_type"]
            loc_label = f"page {loc}" if loc_type == "page" else f"section {loc}"
            relevance = chunk["relevance"]

            lines.append(f"[{source} — {loc_label} | relevance: {relevance:.2f}]")
            lines.append(chunk["text"].strip())
            lines.append("")

        lines.append(
            "Reference the above organizational context where relevant. "
            "Cite specific documents by name in your gap analysis and remediations."
        )

        return "\n".join(lines)

    def get_source_citations(self, chunks: list[dict]) -> list[str]:
        """
        Return a deduplicated list of source documents that contributed
        to a retrieval, for display in the UI.
        """
        seen: dict[str, float] = {}
        for chunk in chunks:
            src = chunk["source"]
            if src not in seen or chunk["relevance"] > seen[src]:
                seen[src] = chunk["relevance"]
        return [
            f"{src}  (relevance: {rel:.2f})"
            for src, rel in sorted(seen.items(), key=lambda x: x[1], reverse=True)
        ]


if __name__ == "__main__":
    """Quick test of the retriever against the current ChromaDB store."""
    print("\n  ControlSense Retriever — Status Check")
    print("  " + "─" * 52)

    r = ControlSenseRetriever()

    print(f"  Documents in store : {r.document_count()} chunks")
    if r.has_documents():
        sources = r.source_list()
        print(f"  Source files       : {len(sources)}")
        for s in sources:
            print(f"    • {s}")

        print("\n  Test query: 'multi-factor authentication privileged accounts'")
        chunks = r.search("multi-factor authentication privileged accounts")
        if chunks:
            print(f"  Retrieved {len(chunks)} chunks:")
            for c in chunks:
                print(f"    [{c['source']} | rel: {c['relevance']:.2f}] {c['text'][:80]}...")
        else:
            print("  No chunks above relevance threshold.")
    else:
        print("\n  No documents ingested yet.")
        print("  Run: python3 rag/ingest.py")
    print()
