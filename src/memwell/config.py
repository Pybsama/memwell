"""Settings, read from environment variables (all prefixed with MEMWELL_)."""

from __future__ import annotations

import os
from dataclasses import dataclass


def _env(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(name)
    return value if value not in (None, "") else default


@dataclass
class Settings:
    data_dir: str = "./data"
    api_key: str | None = None
    embedder: str = "hash"
    embed_model: str = "text-embedding-3-small"
    embed_base_url: str = "https://api.openai.com/v1"
    embed_api_key: str | None = None
    hash_dimensions: int = 384
    chunk_size: int = 1000
    chunk_overlap: int = 100
    host: str = "127.0.0.1"
    port: int = 8000

    @classmethod
    def from_env(cls) -> Settings:
        return cls(
            data_dir=_env("MEMWELL_DATA_DIR", "./data"),
            api_key=_env("MEMWELL_API_KEY"),
            embedder=_env("MEMWELL_EMBEDDER", "hash"),
            embed_model=_env("MEMWELL_EMBED_MODEL", "text-embedding-3-small"),
            embed_base_url=_env("MEMWELL_EMBED_BASE_URL", "https://api.openai.com/v1"),
            embed_api_key=_env("MEMWELL_EMBED_API_KEY", _env("OPENAI_API_KEY")),
            hash_dimensions=int(_env("MEMWELL_HASH_DIMENSIONS", "384")),
            chunk_size=int(_env("MEMWELL_CHUNK_SIZE", "1000")),
            chunk_overlap=int(_env("MEMWELL_CHUNK_OVERLAP", "100")),
            host=_env("MEMWELL_HOST", "127.0.0.1"),
            port=int(_env("MEMWELL_PORT", "8000")),
        )
