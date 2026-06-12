"""
ControlSense Eval Driver -- wires score_single() to the live pipeline.

Runs every example in evals/eval_set.jsonl through the real
ControlSensePipelineOllama (same parse chain, same sanitize pass the app
uses), scores each output with the existing evals/run_evals.score_single(),
and aggregates into the measured figures the model card needs.

Targets (from run_evals.py docstring):
    required mapping accuracy >= 85%
    unexpected-category rate  <  5%

Usage (host, inside the dev venv, Ollama container running):
    source .venv/bin/activate
    python3 evals/score_evals.py --limit 5      # smoke run first
    python3 evals/score_evals.py                # full 100-example run

Notes:
  * Importing the pipeline pulls the full rag package (transformers,
    sentence-transformers) via rag/__init__.py -- expect a slow first
    import. Run on the host where the venv has everything installed.
  * Default host is http://localhost:11434, which works because compose
    currently publishes the Ollama port. If that mapping is removed
    later, pass --host accordingly or re-publish temporarily.
  * "Unexpected-category rate" is score_single's hallucination proxy:
    any produced category not in the example's expected list. That
    includes valid-but-unanticipated mappings, so it overstates true
    hallucination. The frequency table in the results JSON lets you
    separate the two by inspection.

Results are written to evals/results/eval_results_<timestamp>.json and
a model-card-ready summary is printed at the end.
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from evals.run_evals import load_eval_set, score_single
from training.schema import ControlAnalysis, EvalExample


# ---------------------------------------------------------------------------
# Pydantic v1/v2 compatibility
# ---------------------------------------------------------------------------

def _dump(model):
    return model.model_dump() if hasattr(model, "model_dump") else model.dict()


# ---------------------------------------------------------------------------
# Category normalization -- applied to BOTH expected and produced sides so
# zero-padding or case differences never masquerade as scoring misses.
# ---------------------------------------------------------------------------

_CSF_PAT = re.compile(r"^([A-Z]{2}\.[A-Z]{2})-(\d{1,2})$")
_LLM_PAT = re.compile(r"^LLM(\d{1,2})$")


def norm_cat(cat: str) -> str:
    c = (cat or "").strip().upper()
    m = _CSF_PAT.match(c)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}"
    m = _LLM_PAT.match(c)
    if m:
        return f"LLM{int(m.group(1)):02d}"
    return c


def normalize_example(ex: EvalExample) -> EvalExample:
    d = _dump(ex)
    for m in d.get("expected_mappings", []):
        m["category"] = norm_cat(m.get("category", ""))
    return EvalExample(**d)


def normalize_analysis_dict(analysis: dict) -> dict:
    for m in analysis.get("framework_mappings", []) or []:
        if isinstance(m, dict):
            m["category"] = norm_cat(m.get("category", ""))
    return analysis


# ---------------------------------------------------------------------------
# Core run (pipeline injected so it is unit-testable without Ollama)
# ---------------------------------------------------------------------------

def run_scored_evals(pipeline, examples, mode="standard", progress=True):
    item_results = []
    failures = []
    unexpected_freq = {}
    t_start = time.time()

    for i, ex in enumerate(examples, 1):
        ex_n = normalize_example(ex)
        t0 = time.time()
        status = "ok"
        score = None
        err = ""

        try:
            out = pipeline.analyze(ex.control_text, mode=mode)
            analysis = out.get("analysis") if isinstance(out, dict) else None

            if not isinstance(analysis, dict) or "error" in analysis:
                status = "parse_error"
                err = (analysis or {}).get("error", "no analysis dict returned")
            else:
                analysis = normalize_analysis_dict(dict(analysis))
                # control_text is an echo field; inject if the model omitted
                # it so an echo omission does not fail schema validation.
                analysis.setdefault("control_text", ex.control_text)
                # List-typed required fields: default ABSENT ones to [] so a
                # missing key (vs malformed value) does not fail validation.
                # Every default is recorded, so schema looseness stays visible
                # in the results instead of being silently masked.
                defaulted = []
                for fld in ("gaps_identified", "remediation_suggestions", "citations"):
                    if fld not in analysis:
                        analysis[fld] = []
                        defaulted.append(fld)
                try:
                    ca = ControlAnalysis(**analysis)
                except Exception as ve:
                    status = "schema_invalid"
                    err = str(ve)[:300]
                else:
                    score = score_single(ex_n, ca)
                    if defaulted:
                        score["fields_defaulted"] = defaulted
                    for c in score["hallucinated_categories"]:
                        unexpected_freq[c] = unexpected_freq.get(c, 0) + 1
                    score["produced_count"] = len(ca.framework_mappings)
        except Exception as e:  # network, timeout, anything else
            status = "exception"
            err = f"{type(e).__name__}: {e}"[:300]

        elapsed = time.time() - t0
        rec = {
            "eval_id": ex.eval_id,
            "difficulty": getattr(ex, "difficulty", "straightforward"),
            "status": status,
            "seconds": round(elapsed, 1),
        }
        if score:
            rec.update(score)
        else:
            failures.append({"eval_id": ex.eval_id, "status": status, "error": err})
            rec["error"] = err
        item_results.append(rec)

        if progress:
            tag = "ok " if status == "ok" else status[:12]
            acc = f"req_acc={score['required_accuracy']:.2f}" if score else ""
            print(f"  [{i:>3}/{len(examples)}] {ex.eval_id}  {tag:<13} {elapsed:5.1f}s  {acc}")

    return aggregate(item_results, unexpected_freq, time.time() - t_start, failures)


def aggregate(item_results, unexpected_freq, wall_seconds, failures):
    scored = [r for r in item_results if r["status"] == "ok"]
    n_total = len(item_results)
    n_scored = len(scored)

    req_acc = (sum(r["required_accuracy"] for r in scored) / n_scored) if n_scored else 0.0
    produced_total = sum(r.get("produced_count", 0) for r in scored)
    unexpected_total = sum(len(r["hallucinated_categories"]) for r in scored)
    unexpected_rate = (unexpected_total / produced_total) if produced_total else 0.0
    gap_hits = sum(r["gap_keyword_hits"] for r in scored)
    gap_total = sum(r["gap_keyword_total"] for r in scored)
    gap_recall = (gap_hits / gap_total) if gap_total else 0.0

    by_diff = {}
    for r in scored:
        by_diff.setdefault(r["difficulty"], []).append(r["required_accuracy"])
    by_diff = {k: round(sum(v) / len(v), 4) for k, v in sorted(by_diff.items())}

    return {
        "examples_total": n_total,
        "examples_scored": n_scored,
        "failures": len(failures),
        "failure_detail": failures,
        "required_mapping_accuracy": round(req_acc, 4),
        "unexpected_category_rate": round(unexpected_rate, 4),
        "unexpected_category_total": unexpected_total,
        "produced_mappings_total": produced_total,
        "gap_keyword_recall": round(gap_recall, 4),
        "required_accuracy_by_difficulty": by_diff,
        "unexpected_category_frequency": dict(
            sorted(unexpected_freq.items(), key=lambda kv: -kv[1])
        ),
        "wall_seconds": round(wall_seconds, 1),
        "items": item_results,
    }


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

TARGET_REQ_ACC = 0.85
TARGET_UNEXPECTED = 0.05


def print_summary(res):
    line = "-" * 56
    print(f"\n{line}")
    print("ControlSense Eval Results")
    print(line)
    print(f"Examples scored          : {res['examples_scored']}/{res['examples_total']}"
          f"  (failures: {res['failures']})")
    ra = res["required_mapping_accuracy"]
    ur = res["unexpected_category_rate"]
    ra_flag = "PASS" if ra >= TARGET_REQ_ACC else "MISS"
    ur_flag = "PASS" if ur < TARGET_UNEXPECTED else "MISS"
    print(f"Required mapping accuracy: {ra:.1%}   target >= {TARGET_REQ_ACC:.0%}  [{ra_flag}]")
    print(f"Unexpected-category rate : {ur:.1%}   target <  {TARGET_UNEXPECTED:.0%}  [{ur_flag}]")
    print(f"Gap keyword recall       : {res['gap_keyword_recall']:.1%}")
    print(f"By difficulty (req acc)  : {res['required_accuracy_by_difficulty']}")
    top = list(res["unexpected_category_frequency"].items())[:10]
    if top:
        print(f"Top unexpected categories: {top}")
    print(f"Wall time                : {res['wall_seconds']}s")
    print(line)
    print("\nModel-card snippet:\n")
    print(f"Evaluated on {res['examples_scored']} hand-curated controls "
          f"(held out from training): required-mapping accuracy "
          f"{ra:.1%}, unexpected-category rate {ur:.1%}, gap-keyword "
          f"recall {res['gap_keyword_recall']:.1%}. Methodology: "
          f"evals/run_evals.py score_single() over the production "
          f"Ollama pipeline, temperature 0.")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Run scored evals against the live pipeline.")
    ap.add_argument("--eval-set", default="evals/eval_set.jsonl")
    ap.add_argument("--limit", type=int, default=0, help="run only the first N examples")
    ap.add_argument("--offset", type=int, default=0, help="skip the first N examples")
    ap.add_argument("--mode", default="standard", choices=["standard", "org"])
    ap.add_argument("--host", default=None, help="Ollama host (default: env OLLAMA_HOST or localhost:11434)")
    ap.add_argument("--model", default=None, help="Ollama model name (default: env OLLAMA_MODEL or controlsense)")
    ap.add_argument("--out-dir", default="evals/results")
    ap.add_argument("--dry-run", action="store_true", help="validate imports and eval set, no inference")
    args = ap.parse_args()

    examples = load_eval_set(args.eval_set)
    if args.offset:
        examples = examples[args.offset:]
    if args.limit:
        examples = examples[: args.limit]
    print(f"Loaded {len(examples)} eval examples from {args.eval_set}")

    if args.dry_run:
        print("Dry run: eval set loads and validates. Exiting before inference.")
        return 0

    est_lo, est_hi = len(examples) * 20, len(examples) * 35
    print(f"Estimated runtime: {est_lo // 60}-{est_hi // 60} minutes "
          f"at 20-35s per item. Use --limit 5 for a smoke run.\n")

    # Heavy import deferred so --help/--dry-run stay fast.
    from rag.pipeline_ollama import ControlSensePipelineOllama
    pipeline = ControlSensePipelineOllama(
        ollama_host=args.host, model_name=args.model
    )
    pipeline.load_model()

    res = None
    try:
        res = run_scored_evals(pipeline, examples, mode=args.mode)
    except KeyboardInterrupt:
        print("\nInterrupted -- writing partial results.")
        if res is None:
            return 130

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"eval_results_{int(time.time())}.json"
    with open(out_path, "w") as f:
        json.dump(res, f, indent=2)
    print(f"\nFull results written to {out_path}")

    print_summary(res)
    return 0 if res["failures"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
