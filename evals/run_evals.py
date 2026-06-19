"""
ControlSense Eval Harness
Scores model output against hand-curated known-correct answers.
Target: >= 85% required mapping accuracy, < 5% hallucination rate.

Usage (once model is ready):
    python3 evals/run_evals.py --model_output results.jsonl
For now: validates eval set structure and prints a summary.
"""

import json
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).parent.parent))
from training.schema import EvalExample, ControlAnalysis


def load_eval_set(path: str = "evals/eval_set.jsonl") -> List[EvalExample]:
    examples = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                examples.append(EvalExample(**json.loads(line)))
    return examples


def score_single(eval_ex: EvalExample, model_out: ControlAnalysis) -> dict:
    """Score one model output against one eval example."""
    required = [m for m in eval_ex.expected_mappings if m.required]
    produced_cats = {m.category for m in model_out.framework_mappings}
    expected_cats = set()
    for m in eval_ex.expected_mappings:
        expected_cats.add(m.category)
        expected_cats.update(getattr(m, "alternates", []) or [])

    def _hit(m):
        if m.category in produced_cats:
            return True
        return any(a in produced_cats for a in (getattr(m, "alternates", []) or []))

    required_found = sum(1 for m in required if _hit(m))
    hallucinated = [c for c in produced_cats if c not in expected_cats]
    gap_hits = sum(
        1 for kw in eval_ex.expected_gaps_keywords
        if any(kw.lower() in g.lower() for g in model_out.gaps_identified)
    )

    return {
        "eval_id": eval_ex.eval_id,
        "required_accuracy": required_found / len(required) if required else 1.0,
        "hallucinated_categories": hallucinated,
        "gap_keyword_hits": gap_hits,
        "gap_keyword_total": len(eval_ex.expected_gaps_keywords),
    }


def run_eval_set_validation():
    """
    Phase 0 mode: validate the eval set loads cleanly and print a summary.
    Full scoring runs once we have a trained model to evaluate.
    """
    try:
        examples = load_eval_set()
    except FileNotFoundError:
        print("eval_set.jsonl not found — run after populating evals/eval_set.jsonl")
        return

    print(f"\nControlSense Eval Harness — validation mode")
    print(f"{'─' * 48}")
    print(f"Eval examples loaded : {len(examples)}")
    print(f"Required mappings    : {sum(len([m for m in e.expected_mappings if m.required]) for e in examples)}")
    print(f"Total mappings       : {sum(len(e.expected_mappings) for e in examples)}")
    print(f"Target count         : 30 minimum, 50-100 recommended")
    print(f"{'─' * 48}")

    for ex in examples:
        req = len([m for m in ex.expected_mappings if m.required])
        print(f"  {ex.eval_id}  |  {req} required  |  {ex.control_text[:60]}...")

    if len(examples) < 30:
        remaining = 30 - len(examples)
        print(f"\n⚠  Need {remaining} more examples to hit the Phase 0 target.")
    else:
        print(f"\n✓  Eval set meets minimum threshold.")


if __name__ == "__main__":
    run_eval_set_validation()
