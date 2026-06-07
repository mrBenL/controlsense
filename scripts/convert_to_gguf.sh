#!/bin/bash
# Lacunae ControlSense — GGUF Conversion
# Uses llama.cpp Python tools directly — no Docker image dependency.
#
# Usage:
#   source .venv/bin/activate
#   bash scripts/convert_to_gguf.sh

set -e

MERGED_DIR="models/controlsense-merged"
OUTPUT_FILE="models/lacunae-controlsense-q8.gguf"
LLAMA_CPP_DIR="/tmp/llama.cpp-convert"

echo ""
echo "  Lacunae ControlSense — GGUF Conversion"
echo "  ────────────────────────────────────────────────────────"

if [ ! -d "$MERGED_DIR" ]; then
    echo "  ERROR: $MERGED_DIR not found."
    echo "  Run: python3 scripts/prepare_model.py"
    exit 1
fi

if [ -f "$OUTPUT_FILE" ]; then
    SIZE=$(du -h "$OUTPUT_FILE" | cut -f1)
    echo "  GGUF already exists: $OUTPUT_FILE ($SIZE)"
    read -p "  Re-convert? (y/n): " REGEN
    if [ "$REGEN" != "y" ]; then
        echo "  Skipping. Register with Ollama:"
        echo "    ollama create lacunae-controlsense -f scripts/Modelfile"
        exit 0
    fi
fi

echo "  Input  : $MERGED_DIR"
echo "  Output : $OUTPUT_FILE"
echo "  Format : Q4_K_M (~4GB)"
echo ""

# Get llama.cpp conversion tools
if [ ! -d "$LLAMA_CPP_DIR" ]; then
    echo "  Cloning llama.cpp tools (shallow)..."
    git clone --depth 1 https://github.com/ggerganov/llama.cpp "$LLAMA_CPP_DIR" --quiet
    echo "  ✓  llama.cpp ready"
else
    echo "  ✓  llama.cpp tools present"
fi

# Install conversion dependencies
echo "  Installing conversion requirements..."
pip install -q gguf transformers sentencepiece protobuf 2>/dev/null || true
if [ -f "$LLAMA_CPP_DIR/requirements/requirements-convert_hf_to_gguf.txt" ]; then
    pip install -q -r "$LLAMA_CPP_DIR/requirements/requirements-convert_hf_to_gguf.txt" 2>/dev/null || true
fi
echo "  ✓  Dependencies ready"
echo ""
echo "  Converting to GGUF Q4_K_M (10-20 minutes)..."
echo ""

python3 "$LLAMA_CPP_DIR/convert_hf_to_gguf.py" \
    "$MERGED_DIR" \
    --outtype q8_0 \
    --outfile "$OUTPUT_FILE"

echo ""
if [ -f "$OUTPUT_FILE" ]; then
    SIZE=$(du -h "$OUTPUT_FILE" | cut -f1)
    echo "  ✓  $OUTPUT_FILE ($SIZE)"
else
    echo "  ERROR: Output not found."
    exit 1
fi

echo ""
echo "  Registering with Ollama..."
if command -v ollama &> /dev/null; then
    ollama create lacunae-controlsense -f scripts/Modelfile
    echo "  ✓  Registered"
else
    echo "  Ollama not local — will register on docker compose up"
fi

echo ""
echo "  ────────────────────────────────────────────────────────"
echo "  Done. Launch with: docker compose up"
echo "  Open:  http://localhost:7860"
echo ""
