"""
Generate evals/framework_ids.py from the official source PDFs in data/raw/.

The generated module is the arbiter for "fabricated ID" detection in the
eval scorer: a category is fabricated if its format claims membership in a
framework whose official enumeration (extracted from the source document)
does not contain it.

Run from repo root:
    python3 evals/build_framework_ids.py

Sanity gates (build fails if violated):
    NIST CSF 2.0  -> exactly 106 subcategories
    NIST AI RMF   -> exactly 72 subcategories (GOVERN 19, MAP 18,
                     MEASURE 22, MANAGE 13)
    OWASP LLM 2025 -> exactly 10 ids with names
"""

import re
import sys
from datetime import date
from pathlib import Path

try:
    import fitz  # pymupdf, already a project dependency
except ImportError:
    sys.exit("pymupdf required: pip install pymupdf")

RAW = Path("data/raw")
OUT = Path("rag/framework_ids.py")


def pdf_text(path):
    return "\n".join(page.get_text() for page in fitz.open(path))


def main():
    # --- NIST CSF 2.0 -------------------------------------------------
    csf_src = RAW / "NIST_CSF_2.0.pdf"
    csf = sorted(set(re.findall(
        r"\b(?:GV|ID|PR|DE|RS|RC)\.[A-Z]{2}-\d{2}\b", pdf_text(csf_src))))
    if len(csf) != 106:
        sys.exit(f"CSF extraction got {len(csf)} subcategories, expected 106")

    # --- NIST AI RMF 1.0 ----------------------------------------------
    ai_src = RAW / "NIST_AI_RMF_1.0.pdf"
    ai = sorted(
        set(re.findall(r"\b(?:GOVERN|MAP|MEASURE|MANAGE)\s+\d+\.\d+\b",
                       pdf_text(ai_src))),
        key=lambda s: (s.split()[0],
                       [int(x) for x in s.split()[1].split(".")]))
    if len(ai) != 72:
        sys.exit(f"AI RMF extraction got {len(ai)} subcategories, expected 72")

    # --- OWASP LLM Top 10 2025 ------------------------------------------
    ow_src = RAW / "OWASP_LLM_Top10_2025.pdf"
    pairs = re.findall(r"LLM(\d{2}):(?:2025)?\s*([A-Za-z][A-Za-z &\-]+)",
                       pdf_text(ow_src))
    owasp = {}
    for num, name in pairs:
        owasp.setdefault(f"LLM{num}", name.strip())
    if len(owasp) != 10:
        sys.exit(f"OWASP extraction got {len(owasp)} ids, expected 10")

    body = []
    body.append('"""')
    body.append("Official framework ID enumerations. GENERATED FILE - do not edit.")
    body.append(f"Generated {date.today().isoformat()} by evals/build_framework_ids.py from:")
    body.append(f"    {csf_src}")
    body.append(f"    {ai_src}")
    body.append(f"    {ow_src}")
    body.append('"""')
    body.append("")
    body.append("CSF_SUBCATEGORIES = frozenset({")
    for c in csf:
        body.append(f'    "{c}",')
    body.append("})")
    body.append("")
    body.append("AIRMF_SUBCATEGORIES = frozenset({")
    for a in ai:
        body.append(f'    "{a}",')
    body.append("})")
    body.append("")
    body.append("OWASP_LLM_2025 = {")
    for k in sorted(owasp):
        body.append(f'    "{k}": "{owasp[k]}",')
    body.append("}")
    body.append("")
    OUT.write_text("\n".join(body), encoding="utf-8")
    print(f"Wrote {OUT}: CSF={len(csf)} AIRMF={len(ai)} OWASP={len(owasp)}")


if __name__ == "__main__":
    main()
