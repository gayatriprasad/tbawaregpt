from .database import engine, Base
from . import models  # noqa: F401  # ensure models are imported so tables are registered


def init_db():
    # Importing models above ensures KnowledgeChunk is attached to Base.metadata
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("DB initialized (tables created).")
