"""
Lacunae ControlSense — Ollama Model Registration
Called from entrypoint.sh to register the GGUF model with Ollama.
Uses Python for reliable JSON handling and streaming response parsing.
Usage: python3 register_model.py <ollama_host> <model_name>
"""
import json
import sys
import requests

ollama_host = sys.argv[1] if len(sys.argv) > 1 else "http://ollama:11434"
model_name  = sys.argv[2] if len(sys.argv) > 2 else "lacunae-controlsense"

# Minimal Modelfile — system prompt is baked into fine-tuned weights,
# so we only need FROM + PARAMETER here.
MODELFILE = "FROM /models/lacunae-controlsense-q8.gguf\nPARAMETER temperature 0\nPARAMETER num_predict 1500\n"

print(f"  Sending model definition to Ollama...")

try:
    r = requests.post(
        f"{ollama_host}/api/create",
        json={"name": model_name, "modelfile": MODELFILE},
        timeout=600,
        stream=True,
    )

    for line in r.iter_lines():
        if line:
            try:
                data = json.loads(line)
                status = data.get("status", "")
                if status and "writing" not in status.lower():
                    print(f"    {status}")
            except Exception:
                pass

    if r.status_code == 200:
        print(f"  Registration complete.")
    else:
        try:
            body = r.text[:300]
        except:
            body = "(unreadable)"
        print(f"  Registration returned HTTP {r.status_code}: {body}")
        sys.exit(1)

except Exception as e:
    print(f"  ERROR during registration: {e}")
    sys.exit(1)
