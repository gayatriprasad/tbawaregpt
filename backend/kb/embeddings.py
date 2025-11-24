from typing import List
from sentence_transformers import SentenceTransformer

_MODEL = None


def get_embedding_model() -> SentenceTransformer:
    global _MODEL
    if _MODEL is None:
        # Downloads on first use; then cached locally
        _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _MODEL


def embed_texts(texts: List[str]) -> List[list[float]]:
    """
    Takes a list of strings and returns a list of embedding vectors (as Python lists).
    """
    model = get_embedding_model()
    # convert_to_numpy=False gives plain lists/arrays; we normalize to lists
    embeddings = model.encode(texts, show_progress_bar=False)
    return [emb.tolist() for emb in embeddings]
