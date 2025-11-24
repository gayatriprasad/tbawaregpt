from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector

from .database import Base


# Using all-MiniLM-L6-v2 later → 384 dimensions
EMBEDDING_DIM = 384


class KnowledgeChunk(Base):
    __tablename__ = "knowledge_chunks"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String, nullable=False)   # e.g. "who_tb_2023"
    source = Column(String, nullable=False)        # e.g. "WHO_TB_GUIDELINE"
    section_ref = Column(String, nullable=True)    # e.g. "Section 4.2" / "p.23"
    content = Column(Text, nullable=False)

    embedding = Column(Vector(EMBEDDING_DIM), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
