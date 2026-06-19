"""
Mock test for evals/score_evals.py v2 -- proves alternates scoring, the
fabricated/beyond-key split, and OWASP mispairing detection against the
REAL schema, REAL score_single, and REAL framework enumerations.

Run from repo root:
    python3 evals/test_score_evals_mock.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from training.schema import EvalExample
from evals.score_evals import run_scored_evals


def m(fw, fn, cat, conf=0.9):
    return {"framework": fw, "function": fn, "category": cat,
            "confidence": conf, "rationale": "test rationale"}


def rac():
    return {"risk_description": "test risk", "likelihood": "Moderate",
            "impact": "High", "risk_owner_role": "CISO",
            "acceptance_rationale_guidance": "test",
            "review_period": "Annual",
            "compensating_controls_required": ["test control"]}


CANNED = {
    # alpha: alt-hit (PR.AA-01 vs primary -05), one fabricated (DE.CM-11),
    # one valid beyond-key (CIS 14.6), one mispaired OWASP id.
    # citations omitted on purpose.
    "alpha": {"analysis": {
        "control_text": "alpha",
        "framework_mappings": [
            m("NIST CSF 2.0", "PROTECT", "PR.AA-01"),
            m("NIST CSF 2.0", "DETECT", "DE.CM-11"),
            m("CIS 18", "14", "CIS 14.6"),
            m("OWASP LLM Top 10 2025", "LLM06", "LLM06 Prompt Injection"),
        ],
        "gaps_identified": ["No MFA enforcement defined"],
        "risk_acceptance_criteria": rac(),
        "remediation_suggestions": ["Enforce MFA"],
    }},
    "bravo": {"analysis": {"error": "Failed to parse model output",
                           "preview": "x"}},
    # charlie: native AI RMF hit plus a fabricated AI RMF id.
    "charlie": {"analysis": {
        "control_text": "charlie",
        "framework_mappings": [
            m("NIST AI RMF 1.0", "GOVERN", "GOVERN 1.6"),
            m("NIST AI RMF 1.0", "GOVERN", "GOVERN 9.9"),
        ],
        "gaps_identified": [],
        "remediation_suggestions": [],
        "citations": [],
    }},
}


class FakePipeline:
    def analyze(self, control_text, mode="standard", **kw):
        return CANNED[control_text]


EXAMPLES = [
    EvalExample(
        eval_id="ev-A", control_text="alpha", difficulty="straightforward",
        expected_mappings=[
            {"framework": "NIST CSF 2.0", "category": "PR.AA-05",
             "required": True, "alternates": ["PR.AA-1"]},
            {"framework": "NIST CSF 2.0", "category": "DE.CM-03",
             "required": False},
        ],
        expected_gaps_keywords=["mfa"], notes="test",
    ),
    EvalExample(
        eval_id="ev-B", control_text="bravo", difficulty="tricky",
        expected_mappings=[
            {"framework": "NIST CSF 2.0", "category": "PR.DS-01",
             "required": True},
        ],
        expected_gaps_keywords=["encryption"], notes="test",
    ),
    EvalExample(
        eval_id="ev-C", control_text="charlie", difficulty="nuanced",
        expected_mappings=[
            {"framework": "NIST AI RMF", "category": "GOVERN 1.6",
             "required": True},
        ],
        expected_gaps_keywords=[], notes="test",
    ),
]


def main():
    res = run_scored_evals(FakePipeline(), EXAMPLES, progress=False)

    assert res["examples_total"] == 3, res
    assert res["examples_scored"] == 2, res
    assert res["failures"] == 1, res
    assert res["failure_detail"][0]["eval_id"] == "ev-B", res

    # alpha required hit via NORMALIZED alternate PR.AA-1 -> PR.AA-01;
    # charlie hit on native AI RMF id.
    assert res["required_mapping_accuracy"] == 1.0, res

    assert res["produced_mappings_total"] == 6, res
    assert res["fabricated_id_total"] == 2, res
    assert abs(res["fabricated_id_rate"] - 2 / 6) < 1e-4, res
    assert res["fabricated_frequency"] == {"DE.CM-11": 1,
                                           "GOVERN 9.9": 1}, res

    assert res["beyond_key_total"] == 2, res
    assert res["beyond_key_frequency"] == {"CIS 14.6": 1, "LLM06": 1}, res

    assert res["mispaired_owasp_total"] == 1, res
    assert res["gap_keyword_overlap"] == 1.0, res

    alpha = next(r for r in res["items"] if r["eval_id"] == "ev-A")
    assert alpha.get("fields_defaulted") == ["citations"], alpha
    buckets = {p["category"]: p["bucket"] for p in alpha["produced"]}
    assert buckets == {"PR.AA-01": "expected", "DE.CM-11": "fabricated",
                       "CIS 14.6": "beyond_key", "LLM06": "beyond_key"}, buckets
    mis = next(p for p in alpha["produced"] if p["category"] == "LLM06")
    assert mis["mispaired"] is True, mis

    assert res["required_accuracy_by_difficulty"] == {
        "nuanced": 1.0, "straightforward": 1.0}, res

    print("ALL ASSERTIONS PASSED")
    print(f"  required_mapping_accuracy = {res['required_mapping_accuracy']}")
    print(f"  fabricated_id_rate        = {res['fabricated_id_rate']}"
          f"  ({res['fabricated_frequency']})")
    print(f"  beyond_key                = {res['beyond_key_total']} of "
          f"{res['produced_mappings_total']}  "
          f"({res['beyond_key_frequency']})")
    print(f"  mispaired_owasp           = {res['mispaired_owasp_total']}")


if __name__ == "__main__":
    main()
