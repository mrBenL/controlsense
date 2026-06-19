"""
Generate evals/airmf_review_sheet.csv: every AI RMF expected-mapping in the
eval key (written in an invalid CSF-style dialect) with a PROPOSED native
replacement for expert review.

Proposal sources, in priority order:
  1. rule      : conservative keyword rules (high-confidence themes only)
  2. training  : token-overlap vote against the 28 AI RMF mappings in
                 data/training/core_examples.jsonl
  3. REVIEW    : no confident proposal; expert fills in

Edit the proposed_airmf column in place:
  valid AI RMF id  -> replaces the current category
  DROP             -> removes the mapping from the key
  REVIEW or blank  -> left unchanged (apply script skips it)

Then run: python3 evals/apply_key_edits.py
"""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from evals.framework_ids import AIRMF_SUBCATEGORIES

STOP = set("the a an of to for and or in on by all be is are shall must "
           "with that this any not no".split())

RULES = [
    (r"inventor", "GOVERN 1.6", "rule: AI inventory"),
    (r"third.?part|vendor|supplier", "GOVERN 6.1", "rule: third-party AI risk"),
    (r"risk (tolerance|appetite)", "GOVERN 1.3", "rule: risk tolerance"),
    (r"role|accountab|responsib", "GOVERN 2.1", "rule: roles/accountability"),
    (r"decommission|retire|deactivat", "MANAGE 2.4", "rule: supersede/deactivate"),
    (r"monitor", "MANAGE 4.1", "rule: post-deployment monitoring"),
]


def toks(text):
    return [w for w in re.findall(r"[a-z]+", text.lower())
            if w not in STOP and len(w) > 2]


def main():
    votes = defaultdict(Counter)  # token -> Counter(airmf_id)
    for line in open("data/training/core_examples.jsonl"):
        d = json.loads(line)
        asst = next(m["content"] for m in d["messages"]
                    if m["role"] == "assistant")
        user = next(m["content"] for m in d["messages"]
                    if m["role"] == "user")
        try:
            out = json.loads(asst)
        except Exception:
            continue
        ai_cats = [m.get("category") for m in out.get("framework_mappings", [])
                   if "AI RMF" in (m.get("framework") or "")]
        if not ai_cats:
            continue
        for t in set(toks(user)):
            for c in ai_cats:
                votes[t][c] += 1

    rows = []
    for line in open("evals/eval_set.jsonl"):
        d = json.loads(line)
        for m in d["expected_mappings"]:
            if "AI RMF" not in m["framework"]:
                continue
            ctext = d["control_text"]
            proposed, basis = "REVIEW", ""
            for pat, cat, why in RULES:
                if re.search(pat, ctext, re.IGNORECASE):
                    proposed, basis = cat, why
                    break
            if proposed == "REVIEW":
                tally = Counter()
                for t in set(toks(ctext)):
                    for c, n in votes.get(t, {}).items():
                        tally[c] += n
                if tally:
                    best, score = tally.most_common(1)[0]
                    if score >= 2:
                        proposed = best
                        basis = f"training-prior (score {score})"
            if proposed != "REVIEW":
                assert proposed in AIRMF_SUBCATEGORIES, proposed
            rows.append({
                "eval_id": d["eval_id"],
                "required": "Y" if m["required"] else "N",
                "current_category": m["category"],
                "proposed_airmf": proposed,
                "basis": basis,
                "control_text": ctext,
            })

    out = Path("evals/airmf_review_sheet.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    n_rule = sum(1 for r in rows if r["basis"].startswith("rule"))
    n_prior = sum(1 for r in rows if r["basis"].startswith("training"))
    n_rev = sum(1 for r in rows if r["proposed_airmf"] == "REVIEW")
    print(f"Wrote {out}: {len(rows)} rows "
          f"(rule={n_rule}, training-prior={n_prior}, REVIEW={n_rev})")


if __name__ == "__main__":
    main()
