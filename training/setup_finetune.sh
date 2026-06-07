#!/usr/bin/env bash
# ControlSense — Fine-tuning dependency setup
# Run once from ~/controlsense with the venv activated:
#   chmod +x training/setup_finetune.sh
#   training/setup_finetune.sh
#
# Installs CUDA-enabled PyTorch + QLoRA stack into the existing .venv.
# Expected runtime: 5-10 minutes depending on connection.

set -e

echo ""
echo "ControlSense — Fine-tuning setup"
echo "──────────────────────────────────────────────────────"

# ── Verify we're in the right place ───────────────────────────────────────────
if [ ! -f "training/writer.py" ]; then
    echo "ERROR: Run this script from ~/controlsense (project root)."
    exit 1
fi

if [ -z "$VIRTUAL_ENV" ]; then
    echo "ERROR: Activate the venv first: source .venv/bin/activate"
    exit 1
fi

echo "✓  Project root confirmed"
echo "✓  Venv active: $VIRTUAL_ENV"
echo ""

# ── CUDA check ────────────────────────────────────────────────────────────────
echo "Checking NVIDIA driver visibility..."
if command -v nvidia-smi &>/dev/null; then
    nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
    echo "✓  GPU visible"
else
    echo "WARNING: nvidia-smi not found."
    echo "  If you see this in WSL2, ensure you have the NVIDIA WSL2 driver installed"
    echo "  on the Windows host (>=522.06) and have restarted WSL2."
    echo "  Continuing — PyTorch will verify CUDA at runtime."
fi
echo ""

# ── Upgrade pip ───────────────────────────────────────────────────────────────
echo "Upgrading pip..."
pip install --upgrade pip --quiet

# ── PyTorch with CUDA 12.1 ────────────────────────────────────────────────────
# RTX 4080 Laptop + WSL2: CUDA 12.1 wheel is the stable choice.
# If you already have a CUDA-enabled torch, this will upgrade in place.
echo "Installing PyTorch (CUDA 12.1)..."
pip install torch torchvision torchaudio \
    --index-url https://download.pytorch.org/whl/cu121 \
    --quiet
echo "✓  PyTorch installed"

# ── Verify CUDA in PyTorch ────────────────────────────────────────────────────
echo ""
echo "Verifying CUDA availability..."
python3 -c "
import torch
if torch.cuda.is_available():
    print(f'✓  CUDA available: {torch.version.cuda}')
    print(f'   GPU: {torch.cuda.get_device_name(0)}')
    print(f'   VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB')
else:
    print('WARNING: CUDA not available. Training will run on CPU (very slow).')
    print('Check your NVIDIA driver and WSL2 CUDA setup before proceeding.')
"
echo ""

# ── QLoRA / fine-tuning stack ─────────────────────────────────────────────────
echo "Installing fine-tuning stack..."
pip install \
    "transformers>=4.40.0" \
    "peft>=0.10.0" \
    "bitsandbytes>=0.43.0" \
    "accelerate>=0.29.0" \
    "trl>=0.8.6" \
    "datasets>=2.18.0" \
    "huggingface_hub>=0.22.0" \
    "scipy" \
    --quiet
echo "✓  transformers, peft, bitsandbytes, accelerate, trl, datasets installed"

# ── bitsandbytes CUDA check ───────────────────────────────────────────────────
echo ""
echo "Verifying bitsandbytes CUDA integration..."
python3 -c "
import bitsandbytes as bnb
print(f'✓  bitsandbytes {bnb.__version__} loaded')
" 2>/dev/null || echo "WARNING: bitsandbytes CUDA check failed — may still work at training time."

# ── HuggingFace login check ───────────────────────────────────────────────────
echo ""
echo "Checking HuggingFace authentication..."
python3 -c "
try:
    from huggingface_hub import get_token
    token = get_token()
except ImportError:
    from huggingface_hub import HfFolder
    token = HfFolder.get_token()
if token:
    print('✓  HuggingFace token found — model will push to Hub after training')
else:
    print('INFO: No HF token found. Run: huggingface-cli login')
    print('      Fine-tuning will still work — push to Hub will be skipped.')
"

# ── Done ──────────────────────────────────────────────────────────────────────
echo ""
echo "──────────────────────────────────────────────────────"
echo "Setup complete. Next step:"
echo "  python3 training/finetune.py"
echo ""
