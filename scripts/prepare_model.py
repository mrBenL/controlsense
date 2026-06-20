"""
Lacunae ControlSense — Model Preparation Script
Run once on the host machine (with existing Python/CUDA environment)
before the first docker compose up.

What this does:
  1. Loads the LoRA adapter from models/controlsense-adapter/
  2. Merges adapter weights into the base Mistral-7B model
  3. Saves the merged model to models/controlsense-merged/
  4. The separate convert_to_gguf.sh script then converts to GGUF format

Prerequisites:
  - Existing Python venv with transformers, peft, torch installed
  - ~30GB free disk space (temporary)
  - ~32GB RAM (merge happens on CPU)

Usage:
  source .venv/bin/activate
  python3 scripts/prepare_model.py
"""

import json
import sys
import time
from pathlib import Path

ADAPTER_DIR = "models/controlsense-adapter"
MERGED_DIR  = "models/controlsense-merged"
META_FILE   = f"{ADAPTER_DIR}/training_metadata.json"
BASE_MODEL  = "mistralai/Mistral-7B-Instruct-v0.2"

BANNER = """
  ╔══════════════════════════════════════════════════════╗
  ║   Lacunae ControlSense — Model Preparation           ║
  ║   Merging LoRA adapter into base model               ║
  ╚══════════════════════════════════════════════════════╝
"""


def banner(text: str) -> None:
    print(f"\n  {'─' * 54}")
    print(f"  {text}")
    print(f"  {'─' * 54}")


def check_prerequisites() -> str:
    """Verify prerequisites and return base model name."""
    banner("Step 1 — Prerequisites")

    # Check adapter exists
    adapter = Path(ADAPTER_DIR)
    if not (adapter / "adapter_model.safetensors").exists():
        print(f"  ERROR: Adapter not found at {ADAPTER_DIR}/")
        print("  Run training/finetune.py first to train the adapter.")
        sys.exit(1)
    print(f"  ✓  Adapter found: {ADAPTER_DIR}/")

    # Check disk space (~25GB needed)
    import shutil
    free_gb = shutil.disk_usage(".").free / 1e9
    if free_gb < 25:
        print(f"  WARNING: Only {free_gb:.1f}GB free. Need ~25GB for merge.")
        print("  Continue anyway? (y/n): ", end="")
        if input().lower() != "y":  # nosec B322  (input() is safe on Python 3)
            sys.exit(0)
    else:
        print(f"  ✓  Disk space: {free_gb:.1f}GB available")

    # Check RAM
    try:
        import psutil
        ram_gb = psutil.virtual_memory().total / 1e9
        if ram_gb < 24:
            print(f"  WARNING: {ram_gb:.1f}GB RAM. Merge needs ~24GB.")
        else:
            print(f"  ✓  RAM: {ram_gb:.1f}GB available")
    except ImportError:
        pass

    # Read base model from metadata
    base_model = BASE_MODEL
    if Path(META_FILE).exists():
        with open(META_FILE) as f:
            meta = json.load(f)
        base_model = meta.get("base_model", BASE_MODEL)
    print(f"  ✓  Base model: {base_model}")

    return base_model


def merge_adapter(base_model: str) -> None:
    """Merge LoRA adapter into base model and save."""
    banner("Step 2 — Merging LoRA Adapter")
    print("  Loading base model on CPU (this takes ~5 minutes)...")
    print("  Note: merge happens on CPU to avoid VRAM constraints\n")

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from peft import PeftModel

    t0 = time.time()

    # Load tokenizer from adapter (has correct settings)
    print("  Loading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(ADAPTER_DIR)

    # Load base model on CPU with float16 for memory efficiency
    print("  Loading base model (float16, CPU)...")
    base = AutoModelForCausalLM.from_pretrained(
        base_model,
        torch_dtype=torch.float16,
        device_map="cpu",
        low_cpu_mem_usage=True,
    )

    # Load and merge LoRA adapter
    print("  Applying LoRA adapter...")
    model = PeftModel.from_pretrained(base, ADAPTER_DIR)

    print("  Merging weights (this takes ~3 minutes)...")
    model = model.merge_and_unload()

    elapsed = (time.time() - t0) / 60
    print(f"  ✓  Merge complete in {elapsed:.1f} minutes")

    # Save merged model
    banner("Step 3 — Saving Merged Model")
    print(f"  Saving to {MERGED_DIR}/...")
    print("  (This takes ~3 minutes and uses ~14GB disk)")

    Path(MERGED_DIR).mkdir(parents=True, exist_ok=True)
    model.save_pretrained(MERGED_DIR, safe_serialization=True, max_shard_size="500MB")
    tokenizer.save_pretrained(MERGED_DIR)

    # Ensure the SentencePiece tokenizer.model is present in the merged dir.
    # Newer transformers may not emit tokenizer.model during save_pretrained,
    # but the llama.cpp GGUF converter needs it to take the reliable
    # SentencePiece vocab path and avoid a tokenizer-class incompatibility.
    if not Path(f"{MERGED_DIR}/tokenizer.model").exists():
        try:
            from huggingface_hub import hf_hub_download
            import shutil
            tok = hf_hub_download(base_model, "tokenizer.model")
            shutil.copy(tok, f"{MERGED_DIR}/tokenizer.model")
            print("  Added tokenizer.model for GGUF conversion")
        except Exception as e:
            print(f"  WARNING: could not fetch tokenizer.model: {e}")
            print("  GGUF conversion may fail; see README troubleshooting.")

    # Save metadata
    meta = {
        "base_model":   base_model,
        "adapter_dir":  ADAPTER_DIR,
        "merged_at":    time.strftime("%Y-%m-%d %H:%M:%S"),
        "format":       "safetensors",
    }
    with open(f"{MERGED_DIR}/merge_metadata.json", "w") as f:
        json.dump(meta, f, indent=2)

    total_elapsed = (time.time() - t0) / 60
    print(f"  ✓  Saved in {total_elapsed:.1f} minutes total")

    # Show output size
    size_gb = sum(f.stat().st_size for f in Path(MERGED_DIR).rglob("*") if f.is_file()) / 1e9
    print(f"  ✓  Merged model size: {size_gb:.1f}GB")


def main() -> None:
    print(BANNER)

    # Check if already merged
    merged = Path(MERGED_DIR)
    if (merged / "merge_metadata.json").exists():
        print(f"  Merged model already exists at {MERGED_DIR}/")
        print("  Skip merge? (y/n): ", end="")
        if input().lower() == "y":  # nosec B322  (input() is safe on Python 3)
            print("\n  Skipping to GGUF conversion step.")
            print(f"\n  Next: run scripts/convert_to_gguf.sh")
            return

    base_model = check_prerequisites()
    merge_adapter(base_model)

    banner("Done — Next Step")
    print(f"  Merged model saved to: {MERGED_DIR}/")
    print()
    print("  Now run the GGUF conversion:")
    print("    bash scripts/convert_to_gguf.sh")
    print()
    print("  Then launch Lacunae ControlSense:")
    print("    docker compose up")
    print()


if __name__ == "__main__":
    main()
