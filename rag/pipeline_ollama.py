"""
Lacunae ControlSense — Ollama Inference Pipeline
Replaces the transformers+PEFT stack with HTTP calls to a local Ollama instance.

Inference speed improvement:
  Transformers pipeline : ~90-116s per analysis
  Ollama (Q4_K_M GGUF)  : ~20-35s per analysis

Used automatically when OLLAMA_HOST environment variable is set.
Falls back to transformers pipeline if Ollama is unavailable.
"""

import json
import os
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent.parent))

from rag import CHROMA_DIR, N_RETRIEVAL, DOCS_DIR

# Ollama configuration
OLLAMA_HOST       = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL      = os.environ.get("OLLAMA_MODEL", "controlsense")
OLLAMA_TIMEOUT    = 120    # seconds per request
MAX_NEW_TOKENS    = 4096
OLLAMA_RETRY_WAIT = 3      # seconds between connection retries
OLLAMA_MAX_RETRIES = 10    # attempts to connect on startup


class ControlSensePipelineOllama:
    """
    Lacunae ControlSense analysis pipeline using Ollama for inference.

    Provides the same interface as ControlSensePipeline (transformers-based)
    so app.py and assessment.py require no changes.

    Usage:
        pipeline = ControlSensePipelineOllama()
        pipeline.load_model()   # verifies Ollama connection
        result = pipeline.analyze("The organization shall...")
    """

    def __init__(
        self,
        ollama_host: str = None,
        model_name:  str = None,
        chroma_dir:  str = CHROMA_DIR,
    ):
        self.ollama_host = ollama_host or OLLAMA_HOST
        self.model_name  = model_name  or OLLAMA_MODEL
        self.chroma_dir  = chroma_dir
        self._retriever  = None
        self._ready      = False

        # Load system prompt from writer.py
        try:
            from training.writer import SYSTEM_PROMPT
            self._system_prompt = SYSTEM_PROMPT
        except ImportError:
            self._system_prompt = (
                "You are ControlSense, an expert security governance analyst. "
                "When given a security control statement, analyze it and return a complete "
                "JSON response conforming to the ControlAnalysis schema. "
                "Map controls across NIST CSF 2.0, NIST AI RMF, OWASP LLM Top 10, and CIS 18. "
                "Identify all gaps — partial implementation is never accepted as full compliance. "
                "Populate risk_acceptance_criteria whenever gaps exist. "
                "Surface cross_domain_inferences only when specific evidence in the control "
                "text supports the inference. "
                "Return only valid JSON."
            )

    # ── Connection management ──────────────────────────────────────────────────

    def _wait_for_ollama(self, retries: int = OLLAMA_MAX_RETRIES) -> bool:
        """Wait for Ollama to be reachable. Returns True when ready."""
        for attempt in range(1, retries + 1):
            try:
                r = requests.get(f"{self.ollama_host}/api/tags", timeout=5)
                if r.status_code == 200:
                    return True
            except requests.exceptions.ConnectionError:
                pass
            print(f"  Waiting for Ollama ({attempt}/{retries})...")
            time.sleep(OLLAMA_RETRY_WAIT)
        return False

    def _model_is_loaded(self) -> bool:
        """Check if the ControlSense model is available in Ollama."""
        try:
            r = requests.get(f"{self.ollama_host}/api/tags", timeout=5)
            if r.status_code == 200:
                models = [m["name"] for m in r.json().get("models", [])]
                return any(self.model_name in m for m in models)
        except Exception:
            pass
        return False

    # ── Model loading ──────────────────────────────────────────────────────────

    def load_model(self) -> None:
        """
        Verify Ollama connection and model availability.
        Called at app startup — equivalent to loading the transformers model.
        """
        if self._ready:
            return

        print(f"  Connecting to Ollama at {self.ollama_host}...")

        if not self._wait_for_ollama():
            raise RuntimeError(
                f"Cannot connect to Ollama at {self.ollama_host}.\n"
                f"Ensure Ollama is running: docker compose up ollama"
            )

        # Retry — model may have just been registered and needs a moment to index
        print(f"  Checking for model '{self.model_name}'...")
        for attempt in range(6):
            if self._model_is_loaded():
                break
            if attempt < 5:
                print(f"  Model not indexed yet — retrying in 5s ({attempt+1}/6)...")
                time.sleep(5)
        else:
            raise RuntimeError(
                f"Model '{self.model_name}' not found in Ollama.\n"
                f"Run: bash scripts/convert_to_gguf.sh"
            )

        # Warm up: send a minimal request to pre-load the model into GPU memory
        print(f"  Warming up {self.model_name}...")
        try:
            self._generate("Hello", max_tokens=5)
        except Exception as ex:
            print(f"  Warm-up failed (non-fatal): {ex}")

        self._ready = True
        print(f"  ✓  Ollama ready — {self.model_name}")

    # ── Core inference ─────────────────────────────────────────────────────────

    def _generate(self, user_content: str, max_tokens: int = MAX_NEW_TOKENS) -> str:
        """Send a chat completion request to Ollama and return the response text."""
        payload = {
            "model":  self.model_name,
            "messages": [
                {"role": "system", "content": self._system_prompt},
                {"role": "user",   "content": user_content},
            ],
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": max_tokens,
                
            },
        }
        r = requests.post(
            f"{self.ollama_host}/api/chat",
            json=payload,
            timeout=OLLAMA_TIMEOUT,
        )
        r.raise_for_status()
        return r.json()["message"]["content"]

    # ── Analysis ───────────────────────────────────────────────────────────────

    def analyze(
        self,
        control_text:   str,
        mode:           str = "standard",
        n_context:      int = N_RETRIEVAL,
        max_new_tokens: int = None,
    ) -> dict:
        """
        Analyze a security control statement.
        Same signature as ControlSensePipeline.analyze() — drop-in replacement.
        """
        user_content = (
            "Analyze this security control statement and return "
            "a complete ControlAnalysis JSON response:\n\n"
            f'"{control_text}"'
        )

        org_sources    = []
        effective_mode = mode

        # Org mode: inject retrieved context
        if mode == "org":
            self._load_retriever()
            if self._retriever.has_documents():
                chunks = self._retriever.search(control_text, n_results=n_context)
                if chunks:
                    context_block = self._retriever.format_context(chunks)
                    org_sources   = self._retriever.get_source_citations(chunks)
                    user_content  = f"{user_content}\n\n{context_block}"
                else:
                    effective_mode = "org (no relevant chunks found — used model knowledge)"
            else:
                effective_mode = "standard (no org docs ingested)"

        raw = self._generate(user_content, max_tokens=max_new_tokens or MAX_NEW_TOKENS)

        parsed = self._parse_output(raw)
        if isinstance(parsed, dict) and "framework_mappings" in parsed:
            from rag.sanitize import sanitize_framework_mappings
            parsed["framework_mappings"] = sanitize_framework_mappings(parsed.get("framework_mappings", []))
        return {
            "analysis":    parsed,
            "mode":        effective_mode,
            "org_sources": org_sources,
            "raw":         raw,
        }

    def _normalize_keys(self, obj):
        """
        Recursively convert camelCase dict keys to snake_case.
        Handles the case where Ollama inference produces camelCase field names
        even though the model was trained on snake_case output.
        e.g. frameworkMappings → framework_mappings
             gapsIdentified    → gaps_identified
        """
        import re as _re
        def to_snake(name: str) -> str:
            s1 = _re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
            return _re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()

        if isinstance(obj, dict):
            return {to_snake(k): self._normalize_keys(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [self._normalize_keys(i) for i in obj]
        return obj


    def _repair_json(self, text: str) -> str:
        """Add missing closing brackets to incomplete JSON."""
        stack = []
        in_string = False
        escape_next = False
        for char in text:
            if escape_next:
                escape_next = False
                continue
            if char == '\\' and in_string:
                escape_next = True
                continue
            if char == '"':
                in_string = not in_string
                continue
            if in_string:
                continue
            if char in '{[':
                stack.append('}' if char == '{' else ']')
            elif char in '}]':
                if stack and stack[-1] == char:
                    stack.pop()
        return text + ''.join(reversed(stack))

    def _parse_output(self, raw: str) -> dict:
        """Extract and parse JSON from Ollama response.
        Normalizes camelCase → snake_case after parsing to handle
        inference format differences between transformers and Ollama."""
        text = raw.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
        try:
            parsed = json.loads(text)
            return self._normalize_keys(parsed)
        except json.JSONDecodeError:
            pass
        start = text.find("{")
        end   = text.rfind("}") + 1
        if start >= 0 and end > start:
            try:
                parsed = json.loads(text[start:end])
                return self._normalize_keys(parsed)
            except json.JSONDecodeError:
                pass
        # Try JSON repair — model may have stopped before closing outer braces
        start = text.find("{")
        if start >= 0:
            try:
                repaired = self._repair_json(text[start:])
                parsed = json.loads(repaired)
                return self._normalize_keys(parsed)
            except json.JSONDecodeError:
                pass
        # Final fallback: json_repair handles unescaped quotes and other LLM quirks
        try:
            from json_repair import repair_json
            import json as _json
            repaired = repair_json(text[start:] if start >= 0 else text)
            try:
                parsed, _ = _json.JSONDecoder().raw_decode(repaired)
            except Exception:
                parsed = _json.loads(repaired)
            if isinstance(parsed, list) and len(parsed) > 0 and isinstance(parsed[0], dict):
                parsed = parsed[0]
            return self._normalize_keys(parsed)
        except Exception:
            pass
        return {"error": "Failed to parse model output", "preview": text[:400]}

    # ── Retriever ──────────────────────────────────────────────────────────────

    def _load_retriever(self) -> None:
        if self._retriever is None:
            from rag.retriever import ControlSenseRetriever
            self._retriever = ControlSenseRetriever(persist_dir=self.chroma_dir)

    # ── Document management ────────────────────────────────────────────────────

    def ingest_documents(self, docs_dir: str = DOCS_DIR) -> dict:
        from rag.ingest import ingest_documents as _ingest
        return _ingest(docs_dir=docs_dir, persist_dir=self.chroma_dir)

    def status(self) -> dict:
        self._load_retriever()
        doc_count = self._retriever.document_count()
        sources   = self._retriever.source_list() if doc_count > 0 else []
        return {
            "model_loaded":       self._ready,
            "inference_engine":   f"Ollama ({self.model_name})",
            "ollama_host":        self.ollama_host,
            "org_mode_available": doc_count > 0,
            "org_chunk_count":    doc_count,
            "org_sources":        sources,
        }
