from typing import List
from sqlalchemy.orm import Session

from backend.db.models import KnowledgeChunk
from backend.kb.embeddings import embed_texts


def search_similar(db: Session, query: str, k: int = 3) -> List[KnowledgeChunk]:
    # Embed the query
    [query_emb] = embed_texts([query])

    # Use the pgvector comparator on the column (no L2Distance import needed)
    stmt = (
        db.query(KnowledgeChunk)
        .order_by(KnowledgeChunk.embedding.l2_distance(query_emb))
        .limit(k)
    )

    return stmt.all()

