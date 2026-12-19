"""memwell: a self-hosted memory store for AI agents."""

from memwell.chunking import chunk_text
from memwell.config import Settings
from memwell.embeddings import Embedder, HashEmbedder, OpenAICompatibleEmbedder, make_embedder
from memwell.store import Collection, Store

__version__ = "0.1.0"

__all__ = [
    "Collection",
    "Embedder",
    "HashEmbedder",
    "OpenAICompatibleEmbedder",
    "Settings",
    "Store",
    "chunk_text",
    "make_embedder",
]
