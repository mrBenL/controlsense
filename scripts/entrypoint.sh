#!/bin/bash
# Lacunae ControlSense — App Container Entrypoint
set -e

OLLAMA_HOST="${OLLAMA_HOST:-http://ollama:11434}"
OLLAMA_MODEL="${OLLAMA_MODEL:-controlsense}"
MAX_WAIT=180
INTERVAL=5

echo ""
echo "  LACUNAE ControlSense — GRC Policy Analysis"
echo ""

# Wait for Ollama server
echo "  Waiting for Ollama at ${OLLAMA_HOST}..."
elapsed=0
until curl -sf "${OLLAMA_HOST}/api/tags" > /dev/null 2>&1; do
    if [ $elapsed -ge $MAX_WAIT ]; then
        echo "  ERROR: Ollama not ready after ${MAX_WAIT}s"
        exit 1
    fi
    sleep $INTERVAL
    elapsed=$((elapsed + INTERVAL))
    echo "  Waiting... (${elapsed}s)"
done
echo "  Ollama server ready."

# Wait for model — fix: don't use sys.exit() inside try/except
echo "  Waiting for model '${OLLAMA_MODEL}'..."
elapsed=0
until python3 - << PYEOF
import requests, sys
try:
    r = requests.get('${OLLAMA_HOST}/api/tags', timeout=5)
    models = [m['name'] for m in r.json().get('models', [])]
    found = any('${OLLAMA_MODEL}' in m for m in models)
except Exception:
    found = False
sys.exit(0 if found else 1)
PYEOF
do
    if [ $elapsed -ge $MAX_WAIT ]; then
        echo "  ERROR: Model '${OLLAMA_MODEL}' not found after ${MAX_WAIT}s"
        echo "  Check: docker compose logs ollama"
        exit 1
    fi
    sleep $INTERVAL
    elapsed=$((elapsed + INTERVAL))
    echo "  Model not ready yet... (${elapsed}s)"
done

echo "  Model ready."
echo ""
echo "  Starting Lacunae ControlSense UI..."
echo "  Open: http://localhost:7860"
echo ""

exec python3 /app/app.py
