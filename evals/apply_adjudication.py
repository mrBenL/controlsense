"""
Apply expert verdicts from evals/adjudication_sheet.csv to eval_set.jsonl.

Verdict grammar (verdict column; falls back to suggested column if verdict
is blank and suggested is filled):
    ADD_ALT:<id>   add <id> to the required mapping's alternates
    REPLACE:<id>   replace the required category with <id>
    OPTIONAL       demote this mapping required -> optional
    DROP           remove this mapping from the key entirely
    KEY_RIGHT      explicit no-op (key stands; the miss is a real model miss)
    (blank)        no-op

Bulk scoping flags (applied AFTER sheet verdicts; sheet verdicts win):
    --demote AIRMF     demote ALL still-required AI RMF mappings to optional
    --demote OWASP     same for OWASP
  Use these to scope the required-accuracy claim to frameworks where the
  model has demonstrated discrimination, while keeping the demoted entries
  measured as optional coverage. Document the scoping in the model card.

Every <id> is validated against the official enumerations
(evals/framework_ids.py). Aborts before writing on any invalid value.
Backs up eval_set.jsonl first. Run from repo root:
    python3 evals/apply_adjudication.py [--demote AIRMF] [--demote OWASP]
"""

import argparse
import csv
import json
import re
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from rag.framework_ids import (CSF_SUBCATEGORIES, AIRMF_SUBCATEGORIES,
                                 OWASP_LLM_2025)
from evals.score_evals import norm_cat

EVAL_SET = Path("evals/eval_set.jsonl")
SHEET = Path("evals/adjudication_sheet.csv")


def valid_id(cat):
    c = norm_cat(cat)
    if re.match(r"^[A-Z]{2}\.[A-Z]{2}-\d{2}$", c):
        return c in CSF_SUBCATEGORIES
    if re.match(r"^(GOVERN|MAP|MEASURE|MANAGE)\s\d+\.\d+$", c):
        return c in AIRMF_SUBCATEGORIES
    if re.match(r"^LLM\d{2}$", c):
        return c in OWASP_LLM_2025
    m = re.match(r"^CIS\s(\d{1,2})(\.\d{1,2})?$", c)
    if m:
        return 1 <= int(m.group(1)) <= 18
    return False


def fwgroup(cat):
    c = norm_cat(cat)
    if re.match(r"^(GOVERN|MAP|MEASURE|MANAGE)\s", c):
        return "AIRMF"
    if c.startswith("LLM"):
        return "OWASP"
    return "OTHER"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demote", action="append", default=[],
                    choices=["AIRMF", "OWASP"])
    args = ap.parse_args()

    items = [json.loads(l) for l in open(EVAL_SET)]
    by_id = {d["eval_id"]: d for d in items}

    # ---- parse + validate sheet (abort before any write) ---------------
    actions, errors = [], []
    if SHEET.exists():
        for i, row in enumerate(csv.DictReader(open(SHEET,
                                                    encoding="utf-8-sig")), 2):
            # Only the expert-filled verdict column is authoritative. A blank
            # verdict is a deliberate no-op (e.g. AIRMF/OWASP rows handled by
            # the --demote flags). The prefilled `suggested` column is a hint
            # for the human only and is NEVER auto-applied.
            v = (row.get("verdict") or "").strip()
            if not v or v.upper() == "KEY_RIGHT":
                continue
            vu = v.upper()
            act = {"eval_id": row["eval_id"],
                   "required_category": row["required_category"]}
            if vu.startswith("ADD_ALT:") or vu.startswith("REPLACE:"):
                kind, _, ident = v.partition(":")
                ident = ident.strip()
                if not valid_id(ident):
                    errors.append(f"line {i} {row['eval_id']}: "
                                  f"'{ident}' is not a valid framework id")
                    continue
                act.update(kind=kind.upper(), id=norm_cat(ident))
            elif vu == "OPTIONAL":
                act.update(kind="OPTIONAL")
            elif vu == "DROP":
                act.update(kind="DROP")
            else:
                errors.append(f"line {i} {row['eval_id']}: "
                              f"unknown verdict '{v}'")
                continue
            actions.append(act)
    if errors:
        print("ABORTED - fix these sheet values first:")
        for e in errors:
            print("  ", e)
        return 1

    backup = EVAL_SET.with_suffix(f".jsonl.bak.{int(time.time())}")
    shutil.copy(EVAL_SET, backup)

    counts = {"ADD_ALT": 0, "REPLACE": 0, "OPTIONAL": 0, "DROP": 0,
              "not_found": 0}
    for act in actions:
        d = by_id.get(act["eval_id"])
        hit = False
        for m in (d or {}).get("expected_mappings", []):
            if norm_cat(m["category"]) != norm_cat(act["required_category"]):
                continue
            hit = True
            if act["kind"] == "ADD_ALT":
                alts = {norm_cat(a) for a in (m.get("alternates") or [])}
                alts.add(act["id"])
                m["alternates"] = sorted(alts)
            elif act["kind"] == "REPLACE":
                m["category"] = act["id"]
            elif act["kind"] == "OPTIONAL":
                m["required"] = False
            elif act["kind"] == "DROP":
                d["expected_mappings"].remove(m)
            counts[act["kind"]] += 1
            break
        if not hit:
            counts["not_found"] += 1

    demoted = 0
    for fw in args.demote:
        for d in items:
            for m in d["expected_mappings"]:
                if m.get("required") and fwgroup(m["category"]) == fw:
                    m["required"] = False
                    demoted += 1

    with open(EVAL_SET, "w") as f:
        for d in items:
            f.write(json.dumps(d) + "\n")

    from evals.run_evals import load_eval_set
    n = len(load_eval_set(str(EVAL_SET)))

    print(f"Backup           : {backup}")
    for k, v in counts.items():
        print(f"{k:<17}: {v}")
    if args.demote:
        print(f"bulk demoted     : {demoted} ({'+'.join(args.demote)})")
    print(f"Reload validation: {n} examples load clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
