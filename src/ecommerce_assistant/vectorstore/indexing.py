from src.ecommerce_assistant.utils import load_products
from src.ecommerce_assistant.vectorstore.chroma_db import (
    load_vector_store,
    reset_vector_database,
)
from src.ecommerce_assistant.vectorstore.document_builder import build_documents


def build_vector_database(
    csv_path: str, overwrite: bool = False, batch_size=1000
) -> None:
    """
    Build the Chroma vector database.
    """
    from tqdm import tqdm

    print("Loading products...")

    df = load_products(csv_path)

    # Selecting just valid products
    valid_products_df = df[df.is_valid & df.is_active]
    valid_products_df.drop_duplicates(subset="sku", inplace=True)

    print(f"{len(valid_products_df)} products loaded.")

    print("Building LangChain Documents...")

    documents = build_documents(valid_products_df)

    print(f"{len(documents)} documents created.")

    if overwrite:
        reset_vector_database()

    vector_store = load_vector_store()

    print("Generating embeddings...")
    for i in tqdm(range(0, len(documents), batch_size)):
        batch = documents[i : i + batch_size]
        vector_store.add_documents(batch)

    print("Vector database created successfully.")
    print(f"Total documents: {vector_store._collection.count()}")
