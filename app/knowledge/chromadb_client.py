import chromadb
from functools import lru_cache


@lru_cache(maxsize=1)
def get_client() -> chromadb.PersistentClient:
    """Return a singleton ChromaDB PersistentClient stored at ./chroma_db."""
    return chromadb.PersistentClient(path="./chroma_db")
