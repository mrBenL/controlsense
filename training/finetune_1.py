"""
ControlSense — QLoRA Fine-Tuning
Base model : mistralai/Mistral-7B-Instruct-v0.2
Hardware   : RTX 4080 Laptop GPU (12GB VRAM)
Dataset    : data/training/core_examples.jsonl  (168 examples)
Est. time  : ~45–60 minutes
Output     : models/controlsense-adapter/  (LoRA weights)
             models/controlsense-merged/   (optional merged full model)

Run from project root with venv active:
    python3 training/finetune.py

After training, push to HuggingFace Hub:
    python3 training/finetune.py --push
"""

import argparse
import json
import sys
import time
from pathlib import Path

# ── Configuration — edit these if needed ──────────────────────────────────────
BASE_MODEL      = "mistralai/Mistral-7B-Instruct-v0.2"
DATA_PATH       = "data/training/core_examples.jsonl"
ADAPTER_DIR     = "models/controlsense-adapter"
MERGED_DIR      = "models/controlsense-merged"
HF_REPO         = "MrBenL/controlsense"        # set None to skip push
PRIVATE_REPO    = True                          # keep private during dev

# LoRA
LORA_R              = 16
LORA_ALPHA          = 32
LORA_DROPOUT        = 0.05
LORA_TARGET_MODULES = [
    "q_proj", "k_proj", "v_proj", "o_proj",
    "gate_proj", "up_proj", "down_proj",
]

# Training
NUM_EPOCHS          = 3
BATCH_SIZE          = 2       # per-device; effective = BATCH_SIZE * GRAD_ACCUM = 8
GRAD_ACCUM          = 4
LEARNING_RATE       = 2e-4
WEIGHT_DECAY        = 0.001
WARMUP_RATIO        = 0.05
LR_SCHEDULER        = "cosine"
MAX_SEQ_LENGTH      = 4096
SAVE_STEPS          = 50
LOGGING_STEPS       = 10
SEED                = 42
# ──────────────────────────────────────────────────────────────────────────────


def banner(text: str) -> None:
    width = 56
    print(f"\n{'─' * width}")
    print(f"  {text}")
    print(f"{'─' * width}")


def check_environment() -> None:
    banner("ControlSense Fine-Tuning — Environment Check")

    # Python path for project imports
    sys.path.insert(0, str(Path(__file__).parent.parent))

    import torch
    print(f"  PyTorch   : {torch.__version__}")

    if not torch.cuda.is_available():
        print("\n  ERROR: CUDA not available.")
        print("  Run training/setup_finetune.sh first, then verify with:")
        print("    python3 -c 'import torch; print(torch.cuda.is_available())'")
        sys.exit(1)

    gpu = torch.cuda.get_device_name(0)
    vram = torch.cuda.get_device_properties(0).total_memory / 1e9
    print(f"  GPU       : {gpu}")
    print(f"  VRAM      : {vram:.1f} GB")
    print(f"  CUDA      : {torch.version.cuda}")

    if vram < 10:
        print(f"\n  WARNING: {vram:.1f}GB VRAM detected. Mistral 7B needs ~10GB.")
        print("  If this is wrong (known Windows reporting bug), continue.")
        print("  Training will fail fast if VRAM is genuinely insufficient.")

    import transformers, peft, bitsandbytes, trl
    print(f"  transformers : {transformers.__version__}")
    print(f"  peft         : {peft.__version__}")
    print(f"  trl          : {trl.__version__}")
    print(f"  bitsandbytes : {bitsandbytes.__version__}")


def load_training_data() -> list[dict]:
    banner("Loading Training Data")

    path = Path(DATA_PATH)
    if not path.exists():
        print(f"  ERROR: {DATA_PATH} not found.")
        print("  Make sure you've run all batch files first.")
        sys.exit(1)

    examples = []
    skipped  = 0

    with open(path) as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
                # Each record has: {"messages": [...], "metadata": {...}}
                if "messages" not in record:
                    skipped += 1
                    continue
                messages = record["messages"]
                # Validate structure
                roles = [m["role"] for m in messages]
                if roles != ["system", "user", "assistant"]:
                    skipped += 1
                    continue
                examples.append(record)
            except json.JSONDecodeError as e:
                print(f"  WARNING: Skipping malformed line {i}: {e}")
                skipped += 1

    if not examples:
        print("  ERROR: No valid training examples found.")
        sys.exit(1)

    print(f"  Loaded  : {len(examples)} examples")
    if skipped:
        print(f"  Skipped : {skipped} (malformed)")

    # Show category distribution
    from collections import Counter
    cats = Counter(r["metadata"]["category"] for r in examples if "metadata" in r)
    print("\n  Category distribution:")
    for cat, count in sorted(cats.items()):
        bar = "█" * (count // 2)
        print(f"    {cat:<30} {count:3d}  {bar}")

    return examples


def format_for_training(examples: list[dict], tokenizer) -> "datasets.Dataset":
    """Apply Mistral chat template to each example."""
    from datasets import Dataset

    texts = []
    too_long = 0

    for record in examples:
        messages = record["messages"]
        try:
            text = tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=False,
            )
            # Quick length estimate (chars / 3.5 ≈ tokens)
            est_tokens = len(text) / 3.5
            if est_tokens > MAX_SEQ_LENGTH * 0.95:
                too_long += 1
            texts.append({"text": text})
        except Exception as e:
            print(f"  WARNING: Skipping example during formatting: {e}")

    if too_long:
        print(f"\n  NOTE: {too_long} examples approach max_seq_length={MAX_SEQ_LENGTH}.")
        print("  They will be truncated by the trainer — this is expected.")

    print(f"  Formatted : {len(texts)} examples ready for training")
    return Dataset.from_list(texts)


def load_model_and_tokenizer():
    banner("Loading Mistral-7B-Instruct-v0.2 (4-bit NF4)")

    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
    from peft import prepare_model_for_kbit_training

    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
    )

    print(f"  Downloading / loading {BASE_MODEL}")
    print("  (First run downloads ~14GB — subsequent runs use cache)")

    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL, trust_remote_code=True)
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"   # required for causal LM training

    model = AutoModelForCausalLM.from_pretrained(
        BASE_MODEL,
        quantization_config=bnb_config,
        device_map="auto",
        trust_remote_code=True,
    )
    model.config.use_cache = False                 # disable KV cache for training
    if hasattr(model.config, "pretraining_tp"):
        model.config.pretraining_tp = 1            # tensor parallelism = 1 (single GPU)

    model = prepare_model_for_kbit_training(
        model,
        use_gradient_checkpointing=True,
    )

    # Report VRAM usage after model load
    import torch
    allocated = torch.cuda.memory_allocated(0) / 1e9
    reserved  = torch.cuda.memory_reserved(0) / 1e9
    print(f"\n  VRAM after model load:")
    print(f"    Allocated : {allocated:.1f} GB")
    print(f"    Reserved  : {reserved:.1f} GB")

    return model, tokenizer


def apply_lora(model):
    banner("Applying QLoRA (r=16, alpha=32)")

    from peft import LoraConfig, get_peft_model, TaskType

    lora_config = LoraConfig(
        r=LORA_R,
        lora_alpha=LORA_ALPHA,
        target_modules=LORA_TARGET_MODULES,
        lora_dropout=LORA_DROPOUT,
        bias="none",
        task_type=TaskType.CAUSAL_LM,
    )

    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()
    return model


def run_training(model, tokenizer, dataset) -> None:
    banner("Training")

    from transformers import TrainingArguments
    from trl import SFTTrainer, SFTConfig

    # Create output directory
    Path(ADAPTER_DIR).mkdir(parents=True, exist_ok=True)

    total_steps = (len(dataset) // (BATCH_SIZE * GRAD_ACCUM)) * NUM_EPOCHS
    print(f"  Examples      : {len(dataset)}")
    print(f"  Batch size    : {BATCH_SIZE} × {GRAD_ACCUM} accumulation = {BATCH_SIZE * GRAD_ACCUM} effective")
    print(f"  Epochs        : {NUM_EPOCHS}")
    print(f"  Total steps   : ~{total_steps}")
    print(f"  Learning rate : {LEARNING_RATE}")
    print(f"  Output        : {ADAPTER_DIR}")
    print()

    from trl import SFTConfig, SFTTrainer as _SFTTrainer

    # TRL 1.x: max_seq_length is set on the tokenizer, not SFTConfig
    tokenizer.model_max_length = MAX_SEQ_LENGTH

    training_args = SFTConfig(
        output_dir=ADAPTER_DIR,
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        gradient_accumulation_steps=GRAD_ACCUM,
        optim="paged_adamw_32bit",
        save_steps=SAVE_STEPS,
        logging_steps=LOGGING_STEPS,
        learning_rate=LEARNING_RATE,
        weight_decay=WEIGHT_DECAY,
        fp16=False,
        bf16=True,
        max_grad_norm=0.3,
        warmup_ratio=WARMUP_RATIO,
        lr_scheduler_type=LR_SCHEDULER,
        report_to="none",
        seed=SEED,
        dataset_text_field="text",
        packing=False,
    )

    # TRL >= 0.12 uses processing_class; older versions use tokenizer
    try:
        trainer = _SFTTrainer(
            model=model,
            train_dataset=dataset,
            processing_class=tokenizer,
            args=training_args,
        )
    except TypeError:
        trainer = _SFTTrainer(
            model=model,
            train_dataset=dataset,
            tokenizer=tokenizer,
            args=training_args,
        )

    start = time.time()
    trainer.train()
    elapsed = (time.time() - start) / 60
    print(f"\n  Training complete in {elapsed:.1f} minutes")


def save_adapter(model, tokenizer) -> None:
    banner("Saving LoRA Adapter")

    Path(ADAPTER_DIR).mkdir(parents=True, exist_ok=True)
    model.save_pretrained(ADAPTER_DIR)
    tokenizer.save_pretrained(ADAPTER_DIR)

    # Save training metadata
    meta = {
        "base_model": BASE_MODEL,
        "lora_r": LORA_R,
        "lora_alpha": LORA_ALPHA,
        "lora_target_modules": LORA_TARGET_MODULES,
        "num_epochs": NUM_EPOCHS,
        "learning_rate": LEARNING_RATE,
        "training_examples": 168,
        "dataset": DATA_PATH,
    }
    with open(f"{ADAPTER_DIR}/training_metadata.json", "w") as f:
        json.dump(meta, f, indent=2)

    print(f"  Adapter saved to: {ADAPTER_DIR}")
    print(f"  Contents:")
    for p in sorted(Path(ADAPTER_DIR).iterdir()):
        size = p.stat().st_size / 1e6
        print(f"    {p.name:<35} {size:.1f} MB")


def push_to_hub(model, tokenizer) -> None:
    banner("Pushing to HuggingFace Hub")

    try:
        from huggingface_hub import get_token
        token = get_token()
    except ImportError:
        from huggingface_hub import HfFolder
        token = HfFolder.get_token()
    if not token:
        print("  No HF token found. Run: huggingface-cli login")
        print("  Skipping Hub push.")
        return

    print(f"  Repository : {HF_REPO}")
    print(f"  Visibility : {'private' if PRIVATE_REPO else 'public'}")

    try:
        model.push_to_hub(
            HF_REPO,
            private=PRIVATE_REPO,
            token=token,
        )
        tokenizer.push_to_hub(
            HF_REPO,
            private=PRIVATE_REPO,
            token=token,
        )
        print(f"  ✓  Pushed to https://huggingface.co/{HF_REPO}")
    except Exception as e:
        print(f"  ERROR pushing to Hub: {e}")
        print(f"  Adapter is still saved locally at {ADAPTER_DIR}")


def merge_and_save(model, tokenizer) -> None:
    """Merge LoRA weights into the base model for faster inference."""
    banner("Merging LoRA into Base Model (optional)")

    try:
        from peft import PeftModel
        import torch

        print("  Loading base model for merge...")
        from transformers import AutoModelForCausalLM
        base = AutoModelForCausalLM.from_pretrained(
            BASE_MODEL,
            torch_dtype=torch.bfloat16,
            device_map="cpu",   # merge on CPU to avoid VRAM doubling
        )
        merged = PeftModel.from_pretrained(base, ADAPTER_DIR)
        merged = merged.merge_and_unload()

        Path(MERGED_DIR).mkdir(parents=True, exist_ok=True)
        merged.save_pretrained(MERGED_DIR)
        tokenizer.save_pretrained(MERGED_DIR)
        print(f"  ✓  Merged model saved to: {MERGED_DIR}")
        print("  The merged model can be loaded directly with Ollama or llama.cpp")
    except Exception as e:
        print(f"  Merge skipped (non-fatal): {e}")
        print(f"  The LoRA adapter at {ADAPTER_DIR} works for inference via PEFT.")


def main():
    parser = argparse.ArgumentParser(description="ControlSense QLoRA fine-tuning")
    parser.add_argument("--push",  action="store_true", help="Push saved adapter to HF Hub (skips training if adapter exists)")
    parser.add_argument("--merge", action="store_true", help="Merge LoRA into base model after training")
    args = parser.parse_args()

    print("\n")
    print("  ██████╗ ██████╗ ███╗   ██╗████████╗██████╗  ██████╗ ██╗")
    print(" ██╔════╝██╔═══██╗████╗  ██║╚══██╔══╝██╔══██╗██╔═══██╗██║")
    print(" ██║     ██║   ██║██╔██╗ ██║   ██║   ██████╔╝██║   ██║██║")
    print(" ██║     ██║   ██║██║╚██╗██║   ██║   ██╔══██╗██║   ██║██║")
    print(" ╚██████╗╚██████╔╝██║ ╚████║   ██║   ██║  ██║╚██████╔╝███████╗")
    print("  ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝")
    print()
    print("  ControlSense Fine-Tuning  |  Mistral-7B  |  QLoRA")
    print()

    adapter_exists = (Path(ADAPTER_DIR) / "adapter_model.safetensors").exists()

    # ── Push-only mode: adapter already trained, just upload ──────────────
    if args.push and adapter_exists and not args.merge:
        banner("Push-Only Mode — Skipping Training")
        print(f"  Adapter found at: {ADAPTER_DIR}")
        try:
            from huggingface_hub import get_token
            token = get_token()
        except ImportError:
            from huggingface_hub import HfFolder
            token = HfFolder.get_token()
        if not token:
            print("  No HF token found. Run: huggingface-cli login")
            return
        from huggingface_hub import HfApi
        api = HfApi()
        print(f"  Pushing to: {HF_REPO} (private={PRIVATE_REPO})")
        api.create_repo(HF_REPO, private=PRIVATE_REPO, exist_ok=True, repo_type="model")
        api.upload_folder(
            folder_path=ADAPTER_DIR,
            repo_id=HF_REPO,
            repo_type="model",
            ignore_patterns=["checkpoint-*"],
        )
        print(f"  ✓  Pushed to https://huggingface.co/{HF_REPO}")
        return

    # ── Full training pipeline ─────────────────────────────────────────────
    check_environment()

    examples = load_training_data()

    model, tokenizer = load_model_and_tokenizer()

    model = apply_lora(model)

    dataset = format_for_training(examples, tokenizer)

    run_training(model, tokenizer, dataset)

    save_adapter(model, tokenizer)

    if args.push:
        push_to_hub(model, tokenizer)

    if args.merge:
        merge_and_save(model, tokenizer)

    banner("Done")
    print(f"  Adapter : {ADAPTER_DIR}")
    print()
    print("  Next steps:")
    print("    1. Test the adapter:  python3 training/test_inference.py")
    print("    2. Push to Hub:       python3 training/finetune.py --push")
    print("    3. Build the RAG pipeline (Phase 3)")
    print()


if __name__ == "__main__":
    main()
