import os
"""
ControlSense RAG Package
Retrieval-Augmented Generation for organizational policy context.

Usage:
    from rag import ControlSensePipeline

    pipeline = ControlSensePipeline()

    # Standard mode — fine-tuned model only
    result = pipeline.analyze(control_text, mode="standard")

    # Org mode — model + your policy documents
    result = pipeline.analyze(control_text, mode="org")
"""

# Shared constants used across ingest, retriever, and pipeline
EMBEDDING_MODEL   = "all-MiniLM-L6-v2"
COLLECTION_NAME   = "controlsense_org"
CHROMA_DIR        = "data/chromadb"
DOCS_DIR          = "documents"
ADAPTER_DIR       = "models/controlsense-adapter"
HF_REPO           = os.environ.get("HF_REPO", "lacunae/controlsense")

CHUNK_SIZE        = 400   # words per chunk
CHUNK_OVERLAP     = 50    # word overlap between chunks
N_RETRIEVAL       = 4     # default number of chunks to retrieve
DISTANCE_THRESHOLD = 0.5  # cosine distance ceiling (0=identical, 1=unrelated)

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}

# Heavy classes are imported lazily (PEP 562) so that importing the rag
# package for constants or sanitize does NOT drag in transformers /
# sentence-transformers. This also removes the import-time HuggingFace
# network touch structurally (offline env vars remain as defense in depth).
def __getattr__(name):
    if name == "ControlSensePipeline":
        from rag.pipeline import ControlSensePipeline
        return ControlSensePipeline
    if name == "ControlSenseRetriever":
        from rag.retriever import ControlSenseRetriever
        return ControlSenseRetriever
    if name == "ingest_documents":
        from rag.ingest import ingest_documents
        return ingest_documents
    raise AttributeError(f"module 'rag' has no attribute {name!r}")

__all__ = ["ControlSensePipeline", "ControlSenseRetriever", "ingest_documents"]
