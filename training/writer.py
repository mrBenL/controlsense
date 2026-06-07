"""
ControlSense Training Example Writer
Routes core and org examples to separate JSONL files.
Validates against schema before writing.

Usage:
  from training.writer import validate_and_write
  Run status check: python3 training/writer.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from training.schema import ControlAnalysis, TrainingExample

CORE_FILE = "data/training/core_examples.jsonl"
ORG_FILE  = "data/training/org_examples.jsonl"

SYSTEM_PROMPT = (
    "You are ControlSense, an expert security governance analyst. "
    "When given a security control statement, analyze it and return a complete "
    "JSON response conforming to the ControlAnalysis schema. "
    "Map controls across NIST CSF 2.0, NIST AI RMF, OWASP LLM Top 10, and CIS 18. "
    "Identify all gaps — partial implementation is never accepted as full compliance. "
    "Populate risk_acceptance_criteria whenever gaps exist. "
    "Surface cross_domain_inferences only when specific evidence in the control "
    "text supports the inference. "
    "Return only valid JSON."
)


def validate_and_write(analysis_dict: dict, metadata_dict: dict) -> bool:
    try:
        analysis = ControlAnalysis(**analysis_dict)
        metadata = TrainingExample(**metadata_dict)

        target_file = CORE_FILE if metadata.source_type == "core" else ORG_FILE

        record = {
            "messages": [
                {"role": "system",    "content": SYSTEM_PROMPT},
                {"role": "user",      "content": (
                    "Analyze this security control statement and return "
                    "a complete ControlAnalysis JSON response:\n\n"
                    f'"{analysis.control_text}"'
                )},
                {"role": "assistant", "content": analysis.model_dump_json()},
            ],
            "metadata": metadata.model_dump(),
        }

        Path(target_file).parent.mkdir(parents=True, exist_ok=True)
        with open(target_file, "a") as f:
            f.write(json.dumps(record) + "\n")

        tag = "[CORE]" if metadata.source_type == "core" else "[ORG] "
        print(f"✓  {tag} {metadata.example_id} | "
              f"{metadata.category} | "
              f"{analysis.control_text[:55]}...")
        return True

    except Exception as e:
        print(f"✗  Validation failed: {e}")
        return False


def count_examples() -> dict:
    def _count(path):
        try:
            with open(path) as f:
                return sum(1 for line in f if line.strip())
        except FileNotFoundError:
            return 0

    return {
        "core": _count(CORE_FILE),
        "org":  _count(ORG_FILE),
        "total": _count(CORE_FILE) + _count(ORG_FILE),
    }


if __name__ == "__main__":
    counts = count_examples()
    print(f"\nControlSense Training File Status")
    print(f"{'─' * 42}")
    print(f"Core examples  : {counts['core']:>4}  (target: 200)")
    print(f"Org examples   : {counts['org']:>4}  (org-specific additions)")
    print(f"Total          : {counts['total']:>4}")
    print(f"{'─' * 42}")
    print(f"Core file  : {CORE_FILE}")
    print(f"Org file   : {ORG_FILE}")
