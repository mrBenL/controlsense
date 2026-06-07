"""
ControlSense — Adapter Inference Test
Run after fine-tuning to verify the model produces valid ControlAnalysis JSON.

Usage:
    python3 training/test_inference.py
    python3 training/test_inference.py --control "Your control text here"

Runs 3 built-in test controls and reports:
  - JSON validity
  - Required field presence
  - Framework mapping confidence ranges
  - Gap and remediation counts
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

ADAPTER_DIR = "models/controlsense-adapter"

TEST_CONTROLS = [
    # Short/straightforward — should produce a clean, confident mapping
    "Privileged accounts shall be reviewed quarterly to verify that access remains appropriate.",

    # Medium complexity — multiple framework mappings, likely gaps
    "All employees shall complete annual security awareness training.",

    # Complex — should trigger cross-domain inference
    "The organization shall deploy vulnerability scanning tools to identify security weaknesses in all production systems.",
]


def load_model(adapter_dir: str):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    from peft import PeftModel

    print(f"Loading base model + adapter from {adapter_dir}...")

    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
    )

    tokenizer = AutoTokenizer.from_pretrained(adapter_dir)

    base_model_name = "mistralai/Mistral-7B-Instruct-v0.2"
    # Read base model name from saved metadata if available
    meta_path = Path(adapter_dir) / "training_metadata.json"
    if meta_path.exists():
        with open(meta_path) as f:
            meta = json.load(f)
        base_model_name = meta.get("base_model", base_model_name)

    base = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        quantization_config=bnb_config,
        device_map="auto",
    )
    model = PeftModel.from_pretrained(base, adapter_dir)
    model.eval()

    return model, tokenizer


def run_inference(model, tokenizer, control_text: str, max_new_tokens: int = 1200) -> str:
    import torch

    sys.path.insert(0, str(Path(__file__).parent))
    from writer import SYSTEM_PROMPT

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                "Analyze this security control statement and return "
                "a complete ControlAnalysis JSON response:\n\n"
                f'"{control_text}"'
            ),
        },
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,           # greedy for deterministic test
            temperature=1.0,
            pad_token_id=tokenizer.eos_token_id,
        )

    # Decode only the new tokens
    new_tokens = output_ids[0][inputs["input_ids"].shape[1]:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True)


def validate_output(response: str, control_text: str) -> dict:
    """Parse and validate the model's JSON response."""
    result = {
        "control": control_text[:60] + "...",
        "json_valid": False,
        "required_fields": [],
        "missing_fields": [],
        "framework_count": 0,
        "gap_count": 0,
        "remediation_count": 0,
        "has_risk_acceptance": False,
        "confidence_range": None,
        "raw_length": len(response),
    }

    # Try to extract JSON from the response
    raw = response.strip()

    # Handle markdown code blocks
    if "```json" in raw:
        raw = raw.split("```json")[1].split("```")[0].strip()
    elif "```" in raw:
        raw = raw.split("```")[1].split("```")[0].strip()

    try:
        data = json.loads(raw)
        result["json_valid"] = True

        required = [
            "control_text", "framework_mappings",
            "gaps_identified", "remediation_suggestions",
            "risk_acceptance_criteria",
        ]
        for field in required:
            if field in data:
                result["required_fields"].append(field)
            else:
                result["missing_fields"].append(field)

        result["framework_count"]    = len(data.get("framework_mappings", []))
        result["gap_count"]          = len(data.get("gaps_identified", []))
        result["remediation_count"]  = len(data.get("remediation_suggestions", []))
        result["has_risk_acceptance"] = bool(data.get("risk_acceptance_criteria"))

        confidences = [
            m.get("confidence", 0)
            for m in data.get("framework_mappings", [])
            if isinstance(m, dict)
        ]
        if confidences:
            result["confidence_range"] = f"{min(confidences):.2f}–{max(confidences):.2f}"

    except json.JSONDecodeError as e:
        result["parse_error"] = str(e)
        # Show the first 200 chars of the raw response for debugging
        result["raw_preview"] = raw[:200]

    return result


def print_result(r: dict, elapsed: float) -> bool:
    status = "✓" if r["json_valid"] else "✗"
    print(f"\n  {status}  {r['control']}")
    print(f"     JSON valid        : {'Yes' if r['json_valid'] else 'NO — ' + r.get('parse_error', '')}")
    if r["json_valid"]:
        print(f"     Framework maps    : {r['framework_count']}")
        print(f"     Gaps identified   : {r['gap_count']}")
        print(f"     Remediations      : {r['remediation_count']}")
        print(f"     Risk acceptance   : {'Present' if r['has_risk_acceptance'] else 'MISSING'}")
        print(f"     Confidence range  : {r['confidence_range'] or 'n/a'}")
        if r["missing_fields"]:
            print(f"     Missing fields    : {', '.join(r['missing_fields'])}")
    else:
        if "raw_preview" in r:
            print(f"     Response preview  : {r['raw_preview']}")
    print(f"     Inference time    : {elapsed:.1f}s")
    return r["json_valid"] and not r["missing_fields"]


def main():
    parser = argparse.ArgumentParser(description="Test ControlSense adapter inference")
    parser.add_argument("--control", type=str, help="Custom control text to test")
    parser.add_argument("--adapter", type=str, default=ADAPTER_DIR, help="Adapter path")
    args = parser.parse_args()

    print("\n  ControlSense — Adapter Inference Test")
    print("  ─────────────────────────────────────────────────")

    if not Path(args.adapter).exists():
        print(f"\n  ERROR: Adapter not found at {args.adapter}")
        print("  Run python3 training/finetune.py first.")
        sys.exit(1)

    model, tokenizer = load_model(args.adapter)

    controls = [args.control] if args.control else TEST_CONTROLS

    print(f"\n  Running {len(controls)} inference test(s)...\n")

    passed = 0
    for control in controls:
        t0 = time.time()
        response = run_inference(model, tokenizer, control)
        elapsed = time.time() - t0
        result = validate_output(response, control)
        if print_result(result, elapsed):
            passed += 1

    print(f"\n  ─────────────────────────────────────────────────")
    print(f"  Result: {passed}/{len(controls)} tests passed")

    if passed == len(controls):
        print("\n  Adapter looks good. Next steps:")
        print("    python3 training/finetune.py --push   (push to HF Hub)")
        print("    Phase 3: Build RAG pipeline")
    else:
        print("\n  Some tests failed. Check output above.")
        print("  Common causes: training didn't converge, max_new_tokens too low,")
        print("  or the model is producing markdown-wrapped JSON (handled in parser).")
    print()


if __name__ == "__main__":
    main()
