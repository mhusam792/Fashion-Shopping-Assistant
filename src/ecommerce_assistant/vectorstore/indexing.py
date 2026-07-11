from src.ecommerce_assistant.utils import load_dataset
from src.ecommerce_assistant.vectorstore.chroma_db import (
    load_vector_store,
    reset_vector_database,
)
from src.ecommerce_assistant.vectorstore.prefect.tasks import build_documents
from src.ecommerce_assistant.vectorstore.chroma_db import generate_embeddings


def build_vector_database(
    csv_path: str, overwrite: bool = False, batch_size=1000
) -> None:
    """
    Build the Chroma vector database.
    """
    df = load_dataset(path=csv_path, data_file_type="pkl")

    documents = build_documents(df)

    if overwrite:
        reset_vector_database()

    vector_store = load_vector_store()

    generate_embeddings(
        vectore_db=vector_store, documents=documents, batch_size=batch_size
    )
