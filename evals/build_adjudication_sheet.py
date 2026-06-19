"""
Regenerate evals/adjudication_sheet.csv from a full eval results JSON.

One row per MISSED required mapping (primary and any listed alternate both
absent from the model's produced set). Sorted CSF-first so the gating block
is at the top. Single same-family sibling answers are prefilled as
ADD_ALT suggestions for fast review.

Usage (from repo root):
    python3 evals/build_adjudication_sheet.py
    python3 evals/build_adjudication_sheet.py --results evals/results/eval_results_1781289404.json

Verdict column grammar (you fill it in):
    ADD_ALT:<id>   model's sibling is also correct
    REPLACE:<id>   key was wrong
    OPTIONAL       real mapping but should not gate the score
    DROP           should not be in the key
    KEY_RIGHT      real model miss, key stands
    (blank)        inherits the suggested column if present
"""

import argparse
import csv
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from evals.score_evals import norm_cat

FW_ORDER = {"CSF": 0, "OWASP": 1, "AIRMF": 2, "CIS": 3, "OTHER": 4}


def fam(c):
    m = re.match(r"^([A-Z]{2}\.[A-Z]{2})-", c)
    if m:
        return m.group(1)
    m = re.match(r"^(GOVERN|MAP|MEASURE|MANAGE)\s", c)
    if m:
        return m.group(1)
    if c.startswith("LLM"):
        return "OWASP"
    if c.startswith("CIS"):
        return "CIS"
    return "OTHER"


def fwgroup(c):
    if re.match(r"^[A-Z]{2}\.[A-Z]{2}-", c):
        return "CSF"
    if re.match(r"^(GOVERN|MAP|MEASURE|MANAGE)\s", c):
        return "AIRMF"
    if c.startswith("LLM"):
        return "OWASP"
    if c.startswith("CIS"):
        return "CIS"
    return "OTHER"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=None,
                    help="results JSON (default: newest in evals/results/)")
    ap.add_argument("--eval-set", default="evals/eval_set.jsonl")
    ap.add_argument("--out", default="evals/adjudication_sheet.csv")
    args = ap.parse_args()

    results_path = args.results
    if not results_path:
        candidates = sorted(glob.glob("evals/results/eval_results_*.json"),
                            key=lambda p: Path(p).stat().st_size)
        if not candidates:
            sys.exit("No results JSON found in evals/results/")
        results_path = candidates[-1]  # largest = the full run
    print(f"Using results: {results_path}")

    res = json.load(open(results_path))
    items = {r["eval_id"]: r for r in res["items"]}
    key = {json.loads(l)["eval_id"]: json.loads(l)
           for l in open(args.eval_set)}

    rows = []
    for eid, d in key.items():
        r = items.get(eid)
        if not r or r["status"] != "ok":
            continue
        pset = {p["category"] for p in r["produced"]}
        for m in d["expected_mappings"]:
            if not m["required"]:
                continue
            prim = norm_cat(m["category"])
            alts = [norm_cat(a) for a in (m.get("alternates") or [])]
            if prim in pset or any(a in pset for a in alts):
                continue
            sibs = sorted({p for p in pset
                           if fam(p) == fam(prim) and fam(prim) != "OTHER"})
            rows.append({
                "fw": fwgroup(prim),
                "eval_id": eid,
                "difficulty": r["difficulty"],
                "required_category": m["category"],
                "model_gave": " | ".join(p["category"] for p in r["produced"]),
                "sibling_answers": " | ".join(sibs),
                "suggested": f"ADD_ALT:{sibs[0]}" if len(sibs) == 1 else "",
                "verdict": "",
                "control_text": d["control_text"],
            })

    rows.sort(key=lambda r: (FW_ORDER[r["fw"]], r["eval_id"]))
    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    by_fw = Counter(r["fw"] for r in rows)
    prefilled = sum(1 for r in rows if r["suggested"])
    print(f"Wrote {args.out}: {len(rows)} miss rows")
    print(f"  by framework: {dict(by_fw)}")
    print(f"  CSF block (the rows to adjudicate): {by_fw.get('CSF', 0)}")
    print(f"  single-sibling suggestions prefilled: {prefilled}")


if __name__ == "__main__":
    main()
