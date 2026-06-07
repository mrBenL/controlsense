#!/bin/sh
# Lacunae ControlSense — Ollama Startup
set -e

MODEL_NAME="controlsense"
GGUF_PATH="/models/lacunae-controlsense-q8.gguf"
MODELFILE="/scripts/Modelfile"

echo "  Starting Ollama server..."
ollama serve &
OLLAMA_PID=$!

# Wait for server to be ready
echo "  Waiting for Ollama to initialize..."
for i in $(seq 1 30); do
    if ollama list > /dev/null 2>&1; then
        echo "  Ollama server ready."
        break
    fi
    sleep 2
done

# Register model if not present
if ollama list 2>/dev/null | grep -q "$MODEL_NAME"; then
    echo "  Model '$MODEL_NAME' already registered."
else
    echo "  Registering '$MODEL_NAME' from $GGUF_PATH..."
    if [ ! -f "$GGUF_PATH" ]; then
        echo "  ERROR: GGUF not found at $GGUF_PATH"
        wait $OLLAMA_PID
        exit 1
    fi
    if ollama create "$MODEL_NAME" -f "$MODELFILE"; then
        echo "  Model registered successfully."
    else
        echo "  ERROR: ollama create failed."
        wait $OLLAMA_PID
        exit 1
    fi
fi

echo "  Ollama ready."
wait $OLLAMA_PID
