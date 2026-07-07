from pathlib import Path

from langchain_chroma import Chroma
from src.ecommerce_assistant.vectorstore.embedding_model import load_embedding_model
import shutil

PERSIST_DIRECTORY = "../../data/vector_db"


def reset_vector_database(persist_directory: str = PERSIST_DIRECTORY) -> None:
    """
    Delete the existing Chroma database if it exists.
    """
    path = Path(persist_directory)

    if path.exists():
        shutil.rmtree(path)
        print(f"Deleted existing vector database: {persist_directory}")


def load_vector_store() -> Chroma:
    """
    Load or create the Chroma vector store.
    """

    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=load_embedding_model(),
    )
