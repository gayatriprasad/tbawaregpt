from backend.db.database import SessionLocal
from backend.kb.retrieval import search_similar


def main():
    db = SessionLocal()
    try:
        results = search_similar(db, "How does TB spread?", k=3)
        for r in results:
            print(f"[{r.section_ref}] {r.content[:100]}...")
    finally:
        db.close()


if __name__ == "__main__":
    main()
