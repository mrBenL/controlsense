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

from rag.pipeline import ControlSensePipeline
from rag.retriever import ControlSenseRetriever
from rag.ingest import ingest_documents

__all__ = ["ControlSensePipeline", "ControlSenseRetriever", "ingest_documents"]
