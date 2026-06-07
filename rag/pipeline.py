import os
"""
ControlSense — Analysis Pipeline
The single entry point for control statement analysis.
Combines the fine-tuned Mistral adapter with optional
ChromaDB RAG retrieval for org-contextualized analysis.

Two modes:
    standard — fine-tuned model only (fast, general best practice)
    org      — model + org policy documents (slower, org-specific)

Usage:
    from rag.pipeline import ControlSensePipeline

    pipeline = ControlSensePipeline()   # model loaded on first analyze() call

    result = pipeline.analyze(
        "The organization shall implement MFA for all privileged accounts.",
        mode="standard",
    )
    print(result["analysis"])           # parsed ControlAnalysis dict
    print(result["org_sources"])        # contributing docs (org mode only)
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from rag import (
    ADAPTER_DIR, HF_REPO, CHROMA_DIR, N_RETRIEVAL,
)

MAX_NEW_TOKENS = 1500
BASE_MODEL     = "mistralai/Mistral-7B-Instruct-v0.2"



def get_pipeline(**kwargs):
    """
    Factory: returns Ollama pipeline if OLLAMA_HOST is set,
    otherwise returns the transformers pipeline.
    Used by app.py and assessment.py for transparent engine switching.
    """
    if os.environ.get("OLLAMA_HOST"):
        from rag.pipeline_ollama import ControlSensePipelineOllama
        return ControlSensePipelineOllama(**kwargs)
    return ControlSensePipeline(**kwargs)


class ControlSensePipeline:
    """
    Main ControlSense analysis pipeline.

    The model and retriever are loaded lazily on first use.
    For the Gradio UI, instantiate once at app startup and reuse.
    """

    def __init__(
        self,
        adapter_dir: str = ADAPTER_DIR,
        chroma_dir:  str = CHROMA_DIR,
    ):
        self.adapter_dir = adapter_dir
        self.chroma_dir  = chroma_dir

        # Lazy-loaded components
        self._model         = None
        self._tokenizer     = None
        self._retriever     = None
        self._system_prompt = None

    # ── Model loading ──────────────────────────────────────────────────────────

    def load_model(self) -> None:
        """
        Load the fine-tuned model and tokenizer.
        Called automatically on first analyze() — or call explicitly
        at app startup to pre-warm before the first request.
        """
        if self._model is not None:
            return

        import torch
        from transformers import (
            AutoModelForCausalLM,
            AutoTokenizer,
            BitsAndBytesConfig,
        )
        from peft import PeftModel

        print("  Loading ControlSense model...")

        bnb_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16,
            bnb_4bit_use_double_quant=True,
        )

        # Resolve adapter source — local first, Hub fallback
        adapter_path = Path(self.adapter_dir)
        if (adapter_path / "adapter_model.safetensors").exists():
            adapter_source = str(adapter_path)
        else:
            print(f"  Local adapter not found — loading from Hub: {HF_REPO}")
            adapter_source = HF_REPO

        # Read base model name from training metadata if available
        meta_path = adapter_path / "training_metadata.json"
        base_model = BASE_MODEL
        if meta_path.exists():
            try:
                with open(meta_path) as f:
                    meta = json.load(f)
                base_model = meta.get("base_model", BASE_MODEL)
            except Exception:
                pass

        self._tokenizer = AutoTokenizer.from_pretrained(adapter_source)
        self._tokenizer.model_max_length = 4096

        base = AutoModelForCausalLM.from_pretrained(
            base_model,
            quantization_config=bnb_config,
            device_map="auto",
        )
        self._model = PeftModel.from_pretrained(base, adapter_source)
        self._model.eval()

        # Load system prompt from writer.py (single source of truth)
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
                "Return only valid JSON."
            )

        print("  ✓  Model ready")

    # ── Retriever loading ──────────────────────────────────────────────────────

    def _load_retriever(self) -> None:
        if self._retriever is None:
            from rag.retriever import ControlSenseRetriever
            self._retriever = ControlSenseRetriever(persist_dir=self.chroma_dir)

    # ── Core analysis ──────────────────────────────────────────────────────────

    def analyze(
        self,
        control_text: str,
        mode: str = "standard",
        n_context: int = N_RETRIEVAL,
        max_new_tokens: int = None,
    ) -> dict:
        """
        Analyze a security control statement.

        Args:
            control_text: The control statement to analyze.
            mode:         "standard" or "org".
            n_context:    Number of org doc chunks to retrieve (org mode only).

        Returns:
            {
                "analysis":    parsed ControlAnalysis dict (or error dict),
                "mode":        mode actually used (may differ if no org docs),
                "org_sources": list of contributing document names (org mode),
                "raw":         raw model output string,
            }
        """
        import torch

        self.load_model()

        # ── Build user message ─────────────────────────────────────────────────
        user_content = (
            "Analyze this security control statement and return "
            "a complete ControlAnalysis JSON response:\n\n"
            f'"{control_text}"'
        )

        org_sources = []
        effective_mode = mode

        # ── Org mode: inject retrieved context ─────────────────────────────────
        if mode == "org":
            self._load_retriever()

            if self._retriever.has_documents():
                chunks = self._retriever.search(control_text, n_results=n_context)
                if chunks:
                    context_block = self._retriever.format_context(chunks)
                    org_sources   = self._retriever.get_source_citations(chunks)
                    user_content  = f"{user_content}\n\n{context_block}"
                else:
                    # Documents exist but nothing relevant found — note it
                    effective_mode = "org (no relevant chunks found — used model knowledge)"
            else:
                # No documents ingested — fall back gracefully
                effective_mode = "standard (no org docs ingested)"

        # ── Build prompt with chat template ───────────────────────────────────
        messages = [
            {"role": "system", "content": self._system_prompt},
            {"role": "user",   "content": user_content},
        ]

        prompt = self._tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )

        inputs = self._tokenizer(prompt, return_tensors="pt").to(self._model.device)

        # ── Generate ───────────────────────────────────────────────────────────
        with torch.no_grad():
            output_ids = self._model.generate(
                **inputs,
                max_new_tokens=max_new_tokens or MAX_NEW_TOKENS,
                do_sample=False,
                temperature=1.0,
                pad_token_id=self._tokenizer.eos_token_id,
            )

        new_tokens = output_ids[0][inputs["input_ids"].shape[1]:]
        raw = self._tokenizer.decode(new_tokens, skip_special_tokens=True)

        return {
            "analysis":    self._parse_output(raw),
            "mode":        effective_mode,
            "org_sources": org_sources,
            "raw":         raw,
        }

    # ── Output parsing ─────────────────────────────────────────────────────────

    def _parse_output(self, raw: str) -> dict:
        """
        Extract and parse JSON from model output.
        Handles markdown code blocks and leading/trailing text.
        """
        text = raw.strip()

        # Strip markdown code fences if present
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()

        # Direct parse
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Try to extract the JSON object
        start = text.find("{")
        end   = text.rfind("}") + 1
        if start >= 0 and end > start:
            try:
                return json.loads(text[start:end])
            except json.JSONDecodeError:
                pass

        return {
            "error":   "Failed to parse model output as JSON",
            "preview": text[:400],
        }

    # ── Document management ────────────────────────────────────────────────────

    def ingest_documents(self, docs_dir: str = "documents") -> dict:
        """
        Convenience wrapper: ingest documents without importing rag.ingest directly.
        Returns {"files": int, "chunks": int, "errors": list}.
        """
        from rag.ingest import ingest_documents as _ingest
        return _ingest(docs_dir=docs_dir, persist_dir=self.chroma_dir)

    # ── Status ─────────────────────────────────────────────────────────────────

    def status(self) -> dict:
        """Return a summary of pipeline readiness."""
        self._load_retriever()
        doc_count = self._retriever.document_count()
        sources   = self._retriever.source_list() if doc_count > 0 else []
        return {
            "model_loaded":       self._model is not None,
            "adapter_dir":        self.adapter_dir,
            "org_mode_available": doc_count > 0,
            "org_chunk_count":    doc_count,
            "org_sources":        sources,
        }


# ── CLI quick-test ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse
    import time

    parser = argparse.ArgumentParser(description="ControlSense pipeline quick test")
    parser.add_argument(
        "--control",
        default="All user accounts shall be reviewed quarterly for access appropriateness.",
        help="Control statement to analyze",
    )
    parser.add_argument(
        "--mode",
        default="standard",
        choices=["standard", "org"],
        help="Analysis mode",
    )
    args = parser.parse_args()

    print("\n  ControlSense Pipeline — Quick Test")
    print("  " + "─" * 52)

    pipeline = ControlSensePipeline()

    print("\n  Status:")
    status = pipeline.status()
    for k, v in status.items():
        print(f"    {k:<25}: {v}")

    print(f"\n  Control  : {args.control[:70]}...")
    print(f"  Mode     : {args.mode}\n")

    t0 = time.time()
    result = pipeline.analyze(args.control, mode=args.mode)
    elapsed = time.time() - t0

    analysis = result["analysis"]
    if "error" in analysis:
        print(f"  ERROR: {analysis['error']}")
        print(f"  Preview: {analysis.get('preview', '')}")
    else:
        print(f"  ✓  Analysis complete in {elapsed:.1f}s")
        print(f"  Mode used      : {result['mode']}")
        print(f"  Framework maps : {len(analysis.get('framework_mappings', []))}")
        print(f"  Gaps           : {len(analysis.get('gaps_identified', []))}")
        print(f"  Remediations   : {len(analysis.get('remediation_suggestions', []))}")
        print(f"  Risk acceptance: {'Present' if analysis.get('risk_acceptance_criteria') else 'Missing'}")
        if result["org_sources"]:
            print(f"  Org sources    :")
            for src in result["org_sources"]:
                print(f"    • {src}")
    print()
