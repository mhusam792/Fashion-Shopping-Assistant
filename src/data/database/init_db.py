from sqlalchemy import text
from sqlmodel import SQLModel

from src.data.database.session import engine

from src.data.database.models import Product, ProductEmbedding  # noqa: F401


def init_db() -> None:
    """
    Create the pgvector extension (if needed)
    and create all SQLModel tables.
    """

    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))

    SQLModel.metadata.create_all(engine)
    print("Database initialized successfully.")
