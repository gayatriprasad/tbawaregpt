from backend.db.database import SessionLocal
from backend.db.models import KnowledgeChunk
from backend.kb.embeddings import embed_texts
from backend.kb.chunking import simple_chunk_text


DUMMY_TB_TEXT = """
Tuberculosis (TB) is an infectious disease caused by Mycobacterium tuberculosis.
It most commonly affects the lungs (pulmonary TB) but can affect other sites (extra-pulmonary TB).

TB spreads through the air when a person with pulmonary TB coughs, sneezes, or speaks.
Not everyone infected with TB bacteria becomes sick. People with latent TB infection do not have symptoms and are not infectious.

According to WHO and national TB programmes, early diagnosis and appropriate treatment are critical to reduce transmission.
Standardized treatment regimens and adherence support are essential for good outcomes and to prevent drug resistance.

TBawareGPT is designed only to help explain guideline content at a high level.
It cannot recommend specific regimens, doses, or make decisions for individual patients.
"""


def ingest_dummy():
    chunks = simple_chunk_text(DUMMY_TB_TEXT, max_chars=400)
    embeddings = embed_texts(chunks)

    session = SessionLocal()
    try:
        for idx, (chunk, emb) in enumerate(zip(chunks, embeddings), start=1):
            kc = KnowledgeChunk(
                document_id="dummy_tb_v0",
                source="DUMMY",
                section_ref=f"para_{idx}",
                content=chunk,
                embedding=emb,
            )
            session.add(kc)
        session.commit()
        print(f"Ingested {len(chunks)} chunks into knowledge_chunks.")
    finally:
        session.close()


if __name__ == "__main__":
    ingest_dummy()
