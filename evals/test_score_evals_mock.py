"""
Mock test for evals/score_evals.py -- proves the aggregation math against
the REAL training.schema and the REAL evals.run_evals.score_single, using
a fake pipeline so no Ollama instance is needed.

Run from repo root:
    python3 evals/test_score_evals_mock.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from training.schema import EvalExample
from evals.score_evals import run_scored_evals


def m(fw, fn, cat, conf=0.9):
    return {
        "framework": fw,
        "function": fn,
        "category": cat,
        "confidence": conf,
        "rationale": "test rationale",
    }


def rac():
    return {
        "risk_description": "test risk",
        "likelihood": "Moderate -- test",
        "impact": "High -- test",
        "risk_owner_role": "CISO",
        "acceptance_rationale_guidance": "test guidance",
        "review_period": "Annual",
        "compensating_controls_required": ["test control"],
    }


CANNED = {
    # alpha: perfect. PR.AA-5 unpadded on purpose -- normalization must fix it.
    "alpha": {
        "analysis": {
            "control_text": "alpha",
            "framework_mappings": [
                m("NIST CSF 2.0", "PROTECT", "PR.AA-5"),
                m("NIST CSF 2.0", "DETECT", "DE.CM-03"),
            ],
            "gaps_identified": ["No MFA enforcement defined for admins"],
            "risk_acceptance_criteria": rac(),
            "remediation_suggestions": ["Enforce MFA"],
            "citations": [],
        }
    },
    # bravo: 1 of 2 required found; DE.CM-11 and LLM9 are unexpected.
    # citations omitted on purpose -- must be defaulted, recorded, and scored.
    "bravo": {
        "analysis": {
            "control_text": "bravo",
            "framework_mappings": [
                m("NIST CSF 2.0", "IDENTIFY", "ID.AM-01"),
                m("NIST CSF 2.0", "DETECT", "DE.CM-11"),
                m("OWASP LLM Top 10", "LLM09", "LLM9"),
            ],
            "gaps_identified": ["asset inventory incomplete"],
            "risk_acceptance_criteria": rac(),
            "remediation_suggestions": [],
        }
    },
    # charlie: simulated parse failure from the real pipeline contract.
    "charlie": {
        "analysis": {"error": "Failed to parse model output", "preview": "x"}
    },
}


class FakePipeline:
    def analyze(self, control_text, mode="standard", **kw):
        return CANNED[control_text]


EXAMPLES = [
    EvalExample(
        eval_id="ev-A",
        control_text="alpha",
        difficulty="straightforward",
        expected_mappings=[
            {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
            {"framework": "NIST CSF 2.0", "category": "DE.CM-03", "required": True},
        ],
        expected_gaps_keywords=["mfa"],
        notes="test",
    ),
    EvalExample(
        eval_id="ev-B",
        control_text="bravo",
        difficulty="tricky",
        expected_mappings=[
            {"framework": "NIST CSF 2.0", "category": "ID.AM-01", "required": True},
            {"framework": "NIST CSF 2.0", "category": "GV.PO-01", "required": True},
            {"framework": "NIST AI RMF", "category": "GV.RM-06", "required": False},
        ],
        expected_gaps_keywords=["inventory", "ownership"],
        notes="test",
    ),
    EvalExample(
        eval_id="ev-C",
        control_text="charlie",
        difficulty="nuanced",
        expected_mappings=[
            {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        ],
        expected_gaps_keywords=["encryption"],
        notes="test",
    ),
]


def approx(a, b, eps=1e-9):
    return abs(a - b) < eps


def main():
    res = run_scored_evals(FakePipeline(), EXAMPLES, progress=False)

    assert res["examples_total"] == 3, res
    assert res["examples_scored"] == 2, res
    assert res["failures"] == 1, res
    assert res["failure_detail"][0]["eval_id"] == "ev-C", res
    assert res["failure_detail"][0]["status"] == "parse_error", res

    # alpha 1.0 (normalization rescued PR.AA-5), bravo 0.5 -> mean 0.75
    assert approx(res["required_mapping_accuracy"], 0.75), res

    # produced: 2 + 3 = 5; unexpected: DE.CM-11, LLM09 -> 2/5 = 0.4
    assert res["produced_mappings_total"] == 5, res
    assert res["unexpected_category_total"] == 2, res
    assert approx(res["unexpected_category_rate"], 0.4), res
    assert res["unexpected_category_frequency"] == {"DE.CM-11": 1, "LLM09": 1}, res

    # gap keywords: alpha 1/1, bravo 1/2 -> 2/3
    assert res["gap_keyword_recall"] == round(2 / 3, 4), res

    assert res["required_accuracy_by_difficulty"] == {
        "straightforward": 1.0,
        "tricky": 0.5,
    }, res

    bravo = next(r for r in res["items"] if r["eval_id"] == "ev-B")
    assert bravo.get("fields_defaulted") == ["citations"], bravo

    print("ALL ASSERTIONS PASSED")
    print(f"  required_mapping_accuracy = {res['required_mapping_accuracy']}")
    print(f"  unexpected_category_rate  = {res['unexpected_category_rate']}")
    print(f"  gap_keyword_recall        = {round(res['gap_keyword_recall'], 4)}")
    print(f"  by_difficulty             = {res['required_accuracy_by_difficulty']}")
    print(f"  unexpected_frequency      = {res['unexpected_category_frequency']}")


if __name__ == "__main__":
    main()
