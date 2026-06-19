"""
Apply expert-adjudicated edits to evals/eval_set.jsonl.

  1. Hardcoded adjudication (2026-06-12, eval-0001):
       PR.AA-05 gains alternate PR.AA-01 (model pick judged defensible)
       DE.CM-03 demoted required -> optional (UBA/continuous monitoring,
       not periodic review)
  2. AI RMF dialect fixes from evals/airmf_review_sheet.csv:
       proposed_airmf = valid AI RMF id -> replaces current category
       proposed_airmf = DROP            -> mapping removed
       proposed_airmf = REVIEW or blank -> skipped (unchanged)

Aborts without writing if any sheet value is neither valid, DROP, REVIEW,
nor blank. Original is backed up to eval_set.jsonl.bak.<timestamp>.

Run from repo root:
    python3 evals/apply_key_edits.py
"""

import csv
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from rag.framework_ids import AIRMF_SUBCATEGORIES

EVAL_SET = Path("evals/eval_set.jsonl")
SHEET = Path("evals/airmf_review_sheet.csv")


def main():
    items = [json.loads(l) for l in open(EVAL_SET)]
    by_id = {d["eval_id"]: d for d in items}

    # --- sheet validation pass (abort before any write) -----------------
    edits, drops, skipped, errors = [], [], 0, []
    if SHEET.exists():
        for row in csv.DictReader(open(SHEET, encoding="utf-8-sig")):
            p = (row.get("proposed_airmf") or "").strip()
            if p in ("", "REVIEW"):
                skipped += 1
                continue
            if p.upper() == "DROP":
                drops.append(row)
            elif p in AIRMF_SUBCATEGORIES:
                edits.append(row)
            else:
                errors.append(f"{row['eval_id']}: '{p}' is not a valid "
                              f"AI RMF id (and not DROP/REVIEW)")
    if errors:
        print("ABORTED - fix these sheet values first:")
        for e in errors:
            print("  ", e)
        return 1

    backup = EVAL_SET.with_suffix(f".jsonl.bak.{int(time.time())}")
    shutil.copy(EVAL_SET, backup)

    # --- 1. hardcoded eval-0001 adjudication ----------------------------
    adj = 0
    e1 = by_id.get("eval-0001")
    if e1:
        for m in e1["expected_mappings"]:
            if m["category"] == "PR.AA-05":
                alts = set(m.get("alternates") or [])
                alts.add("PR.AA-01")
                m["alternates"] = sorted(alts)
                adj += 1
            if m["category"] == "DE.CM-03" and m.get("required"):
                m["required"] = False
                adj += 1

    # --- 2. sheet edits --------------------------------------------------
    replaced = removed = missed = 0
    for row in edits:
        d = by_id.get(row["eval_id"])
        hit = False
        for m in (d or {}).get("expected_mappings", []):
            if ("AI RMF" in m["framework"]
                    and m["category"] == row["current_category"]):
                m["category"] = row["proposed_airmf"]
                replaced += 1
                hit = True
                break
        if not hit:
            missed += 1
    for row in drops:
        d = by_id.get(row["eval_id"])
        if d:
            before = len(d["expected_mappings"])
            d["expected_mappings"] = [
                m for m in d["expected_mappings"]
                if not ("AI RMF" in m["framework"]
                        and m["category"] == row["current_category"])]
            removed += before - len(d["expected_mappings"])

    with open(EVAL_SET, "w") as f:
        for d in items:
            f.write(json.dumps(d) + "\n")

    # --- reload validation ----------------------------------------------
    from evals.run_evals import load_eval_set
    n = len(load_eval_set(str(EVAL_SET)))

    print(f"Backup            : {backup}")
    print(f"eval-0001 edits   : {adj} applied")
    print(f"AI RMF replaced   : {replaced}")
    print(f"AI RMF dropped    : {removed}")
    print(f"Skipped (REVIEW)  : {skipped}")
    if missed:
        print(f"WARNING not found : {missed} sheet rows matched no mapping")
    print(f"Reload validation : {n} examples load clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
