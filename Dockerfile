# Lacunae ControlSense — Production Container
# Lightweight Python app. GPU inference is handled by the Ollama sidecar.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Runtime libraries only — no compiler, all wheels are prebuilt
RUN apt-get update && apt-get install -y --no-install-recommends \
        libgomp1 \
        curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

ENV HF_HOME=/app/.cache/huggingface
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"

COPY app.py assessment.py ./
COPY rag/ ./rag/
COPY scripts/ ./scripts/

RUN mkdir -p documents data/chromadb models gap_registers

RUN groupadd -r lacunae && useradd -m -r -g lacunae -u 1000 lacunae \
 && chown -R lacunae:lacunae /app
USER lacunae

EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:7860/ || exit 1
ENTRYPOINT ["/bin/bash", "/app/scripts/entrypoint.sh"]
