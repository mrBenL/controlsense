"""
ControlSense Eval Driver v2 -- wires score_single() to the live pipeline.

Scoring design (expert-adjudicated 2026-06-12):
  * Required mappings hit on the primary category OR any listed alternate
    (ExpectedMapping.alternates, per-item expert judgment).
  * Two metrics replace the old single "unexpected" number:
      - fabricated_id_rate  : produced categories that do NOT exist in the
        official framework enumeration (extracted from the source PDFs in
        data/raw/ by evals/build_framework_ids.py). This is the headline
        hallucination number, target < 5%.
      - beyond_key          : real, validly-formatted categories the answer
        key did not list. A thoroughness/coverage diagnostic, not an error.
  * OWASP ids are compared by LLMxx prefix; an id paired with the wrong
    2025 name (e.g. "LLM06 Prompt Injection") is flagged as mispaired.
  * CIS coverage is partial: format and 1-18 range only (no official
    safeguard enumeration shipped in data/raw/).
  * Gap keyword metric is reported as OVERLAP with the key author's gap
    list, not gap quality.

Usage (host, inside the dev venv, Ollama container running):
    python3 evals/score_evals.py --limit 5      # smoke run
    python3 evals/score_evals.py                # full set
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from evals.run_evals import load_eval_set, score_single
from rag.framework_ids import (CSF_SUBCATEGORIES, AIRMF_SUBCATEGORIES,
                                 OWASP_LLM_2025)
from training.schema import ControlAnalysis, EvalExample


def _dump(model):
    return model.model_dump() if hasattr(model, "model_dump") else model.dict()


# ---------------------------------------------------------------------------
# Normalization and classification
# ---------------------------------------------------------------------------

_CSF_PAT   = re.compile(r"^([A-Z]{2}\.[A-Z]{2})-(\d{1,2})$")
_AIRMF_PAT = re.compile(r"^(GOVERN|MAP|MEASURE|MANAGE)\s+(\d+\.\d+)$")
_LLM_PAT   = re.compile(r"^LLM\s*(\d{1,2})\b[:\s]*(.*)$", re.IGNORECASE)
_CIS_PAT   = re.compile(r"^CIS\s+(\d{1,2})(?:\.(\d{1,2}))?$", re.IGNORECASE)


def norm_cat(cat):
    """Canonical compare-key for a category string."""
    c = (cat or "").strip()
    m = _LLM_PAT.match(c)
    if m:
        return f"LLM{int(m.group(1)):02d}"
    c = c.upper()
    m = _CSF_PAT.match(c)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}"
    m = _AIRMF_PAT.match(c)
    if m:
        return f"{m.group(1)} {m.group(2)}"
    m = _CIS_PAT.match(c)
    if m:
        minor = f".{int(m.group(2))}" if m.group(2) else ""
        return f"CIS {int(m.group(1))}{minor}"
    return c


def classify(cat_raw):
    """
    -> (compare_key, klass, mispaired)
    klass in {"valid", "fabricated", "unclassified"}.
    mispaired True when an OWASP id carries the wrong 2025 name.
    """
    key = norm_cat(cat_raw)
    raw = (cat_raw or "").strip()

    m = _LLM_PAT.match(raw)
    if m:
        if key not in OWASP_LLM_2025:
            return key, "fabricated", False
        name = m.group(2).strip().strip(":").strip()
        if name:
            canon = OWASP_LLM_2025[key].lower()
            given = name.lower()
            if canon not in given and given not in canon:
                return key, "valid", True
        return key, "valid", False

    if _CSF_PAT.match(key):
        return key, ("valid" if key in CSF_SUBCATEGORIES else "fabricated"), False

    if _AIRMF_PAT.match(key):
        return key, ("valid" if key in AIRMF_SUBCATEGORIES else "fabricated"), False

    m = _CIS_PAT.match(key)
    if m:
        major = int(key.split()[1].split(".")[0])
        return key, ("valid" if 1 <= major <= 18 else "fabricated"), False

    return key, "unclassified", False


def normalize_example(ex):
    d = _dump(ex)
    for m in d.get("expected_mappings", []):
        m["category"] = norm_cat(m.get("category", ""))
        m["alternates"] = [norm_cat(a) for a in (m.get("alternates") or [])]
    return EvalExample(**d)


def expected_key_set(ex_n):
    s = set()
    for m in ex_n.expected_mappings:
        s.add(m.category)
        s.update(getattr(m, "alternates", []) or [])
    return s


def normalize_analysis_dict(analysis):
    for m in analysis.get("framework_mappings", []) or []:
        if isinstance(m, dict):
            m["_raw_category"] = m.get("category", "")
            m["category"] = norm_cat(m.get("category", ""))
    return analysis


# ---------------------------------------------------------------------------
# Core run (pipeline injected; unit-testable without Ollama)
# ---------------------------------------------------------------------------

def run_scored_evals(pipeline, examples, mode="standard", progress=True):
    item_results = []
    failures = []
    beyond_freq = {}
    fabricated_freq = {}
    t_start = time.time()

    for i, ex in enumerate(examples, 1):
        ex_n = normalize_example(ex)
        exp_keys = expected_key_set(ex_n)
        t0 = time.time()
        status = "ok"
        score = None
        produced_records = []
        err = ""

        try:
            out = pipeline.analyze(ex.control_text, mode=mode)
            analysis = out.get("analysis") if isinstance(out, dict) else None

            if not isinstance(analysis, dict) or "error" in analysis:
                status = "parse_error"
                err = (analysis or {}).get("error", "no analysis dict returned")
            else:
                analysis = normalize_analysis_dict(dict(analysis))
                analysis.setdefault("control_text", ex.control_text)
                defaulted = []
                for fld in ("gaps_identified", "remediation_suggestions",
                            "citations"):
                    if fld not in analysis:
                        analysis[fld] = []
                        defaulted.append(fld)
                raws = {m.get("category"): m.pop("_raw_category", m.get("category"))
                        for m in analysis.get("framework_mappings", [])
                        if isinstance(m, dict)}
                try:
                    ca = ControlAnalysis(**analysis)
                except Exception as ve:
                    status = "schema_invalid"
                    err = str(ve)[:300]
                else:
                    score = score_single(ex_n, ca)
                    if defaulted:
                        score["fields_defaulted"] = defaulted
                    for m in ca.framework_mappings:
                        key, klass, mis = classify(raws.get(m.category,
                                                            m.category))
                        bucket = ("expected" if key in exp_keys
                                  else klass if klass == "fabricated"
                                  else "beyond_key")
                        if bucket == "fabricated":
                            fabricated_freq[key] = fabricated_freq.get(key, 0) + 1
                        elif bucket == "beyond_key":
                            beyond_freq[key] = beyond_freq.get(key, 0) + 1
                        produced_records.append({
                            "category": key,
                            "framework": m.framework,
                            "confidence": m.confidence,
                            "bucket": bucket,
                            "mispaired": mis,
                        })
        except Exception as e:
            status = "exception"
            err = f"{type(e).__name__}: {e}"[:300]

        elapsed = time.time() - t0
        rec = {
            "eval_id": ex.eval_id,
            "difficulty": getattr(ex, "difficulty", "straightforward"),
            "status": status,
            "seconds": round(elapsed, 1),
            "produced": produced_records,
        }
        if score:
            rec.update({k: v for k, v in score.items()
                        if k != "hallucinated_categories"})
        else:
            failures.append({"eval_id": ex.eval_id, "status": status,
                             "error": err})
            rec["error"] = err
        item_results.append(rec)

        if progress:
            tag = "ok " if status == "ok" else status[:12]
            acc = (f"req_acc={score['required_accuracy']:.2f}"
                   if score else "")
            print(f"  [{i:>3}/{len(examples)}] {ex.eval_id}  {tag:<13} "
                  f"{elapsed:5.1f}s  {acc}")

    return aggregate(item_results, beyond_freq, fabricated_freq,
                     time.time() - t_start, failures)


def aggregate(item_results, beyond_freq, fabricated_freq, wall_seconds,
              failures):
    scored = [r for r in item_results if r["status"] == "ok"]
    n_scored = len(scored)

    req_acc = (sum(r["required_accuracy"] for r in scored) / n_scored
               if n_scored else 0.0)
    produced_total = sum(len(r["produced"]) for r in scored)
    fab_total = sum(1 for r in scored for p in r["produced"]
                    if p["bucket"] == "fabricated")
    beyond_total = sum(1 for r in scored for p in r["produced"]
                       if p["bucket"] == "beyond_key")
    mispaired_total = sum(1 for r in scored for p in r["produced"]
                          if p["mispaired"])
    gap_hits = sum(r["gap_keyword_hits"] for r in scored)
    gap_total = sum(r["gap_keyword_total"] for r in scored)

    by_diff = {}
    for r in scored:
        by_diff.setdefault(r["difficulty"], []).append(r["required_accuracy"])
    by_diff = {k: round(sum(v) / len(v), 4) for k, v in sorted(by_diff.items())}

    return {
        "examples_total": len(item_results),
        "examples_scored": n_scored,
        "failures": len(failures),
        "failure_detail": failures,
        "required_mapping_accuracy": round(req_acc, 4),
        "fabricated_id_rate": round(fab_total / produced_total, 4)
                              if produced_total else 0.0,
        "fabricated_id_total": fab_total,
        "beyond_key_total": beyond_total,
        "beyond_key_rate": round(beyond_total / produced_total, 4)
                           if produced_total else 0.0,
        "mispaired_owasp_total": mispaired_total,
        "produced_mappings_total": produced_total,
        "gap_keyword_overlap": round(gap_hits / gap_total, 4)
                               if gap_total else 0.0,
        "required_accuracy_by_difficulty": by_diff,
        "fabricated_frequency": dict(sorted(fabricated_freq.items(),
                                            key=lambda kv: -kv[1])),
        "beyond_key_frequency": dict(sorted(beyond_freq.items(),
                                            key=lambda kv: -kv[1])),
        "wall_seconds": round(wall_seconds, 1),
        "items": item_results,
    }


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

TARGET_REQ_ACC = 0.85
TARGET_FABRICATED = 0.05


def print_summary(res):
    line = "-" * 60
    print(f"\n{line}")
    print("ControlSense Eval Results")
    print(line)
    print(f"Examples scored           : {res['examples_scored']}"
          f"/{res['examples_total']}  (failures: {res['failures']})")
    ra = res["required_mapping_accuracy"]
    fr = res["fabricated_id_rate"]
    ra_flag = "PASS" if ra >= TARGET_REQ_ACC else "MISS"
    fr_flag = "PASS" if fr < TARGET_FABRICATED else "MISS"
    print(f"Required mapping accuracy : {ra:.1%}   target >= "
          f"{TARGET_REQ_ACC:.0%}  [{ra_flag}]")
    print(f"Fabricated-ID rate        : {fr:.1%}   target <  "
          f"{TARGET_FABRICATED:.0%}   [{fr_flag}]  (true hallucination)")
    print(f"Mappings beyond key       : {res['beyond_key_total']} of "
          f"{res['produced_mappings_total']} produced (diagnostic)")
    print(f"OWASP id-name mispairings : {res['mispaired_owasp_total']}")
    print(f"Gap keyword overlap       : {res['gap_keyword_overlap']:.1%}"
          f"   (overlap with key author's list)")
    print(f"By difficulty (req acc)   : "
          f"{res['required_accuracy_by_difficulty']}")
    if res["fabricated_frequency"]:
        print(f"Fabricated IDs            : {res['fabricated_frequency']}")
    top = list(res["beyond_key_frequency"].items())[:8]
    if top:
        print(f"Top beyond-key categories : {top}")
    print(f"Wall time                 : {res['wall_seconds']}s")
    print(line)
    print("\nModel-card snippet:\n")
    print(f"Evaluated on {res['examples_scored']} expert-curated controls "
          f"(held out from training): required-mapping accuracy {ra:.1%} "
          f"(exact or expert-listed alternate), fabricated-framework-ID "
          f"rate {fr:.1%} validated against the official NIST CSF 2.0, "
          f"NIST AI RMF 1.0, and OWASP LLM Top 10 2025 enumerations, "
          f"gap-keyword overlap "
          f"{res['gap_keyword_overlap']:.1%}. The model additionally "
          f"produced {res['beyond_key_total']} valid mappings beyond the "
          f"answer key. Methodology: evals/score_evals.py over the "
          f"production Ollama pipeline, temperature 0.")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(
        description="Run scored evals against the live pipeline.")
    ap.add_argument("--eval-set", default="evals/eval_set.jsonl")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--mode", default="standard",
                    choices=["standard", "org"])
    ap.add_argument("--host", default=None)
    ap.add_argument("--model", default=None)
    ap.add_argument("--out-dir", default="evals/results")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    examples = load_eval_set(args.eval_set)
    if args.offset:
        examples = examples[args.offset:]
    if args.limit:
        examples = examples[: args.limit]
    print(f"Loaded {len(examples)} eval examples from {args.eval_set}")

    if args.dry_run:
        print("Dry run: eval set loads and validates. Exiting.")
        return 0

    est_lo, est_hi = len(examples) * 20, len(examples) * 35
    print(f"Estimated runtime: {est_lo // 60}-{est_hi // 60} minutes.\n")

    from rag.pipeline_ollama import ControlSensePipelineOllama
    pipeline = ControlSensePipelineOllama(
        ollama_host=args.host, model_name=args.model)
    pipeline.load_model()

    res = run_scored_evals(pipeline, examples, mode=args.mode)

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
