from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document

from src.ecommerce_assistant.vectorstore.embedding_model import load_embedding_model
import shutil
from tqdm import tqdm


def reset_vector_database(persist_directory: str | Path) -> None:
    """
    Delete the existing Chroma database if it exists.
    """
    path = Path(persist_directory)

    print("Resetting vector DataBase...")

    if path.exists():
        shutil.rmtree(path)
        print(f"Deleted existing vector database: {persist_directory}")


def load_vector_store(persist_directory: str | Path, model: str, device: str) -> Chroma:
    """
    Load or create the Chroma vector store.
    """

    print("Loading vectore DataBase...")
    return Chroma(
        persist_directory=persist_directory,
        embedding_function=load_embedding_model(model=model, device=device),
    )


def generate_embeddings(vector_db: Chroma, documents: Document, batch_size: int = 1000):
    print("Generating embeddings...")

    for i in tqdm(range(0, len(documents), batch_size)):
        batch = documents[i : i + batch_size]
        vector_db.add_documents(batch)

    print("Vector database created successfully.")
    print(f"Total documents: {vector_db._collection.count()}")
