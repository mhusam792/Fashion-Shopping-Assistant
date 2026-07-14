# build_embedding.py
from sqlmodel import Session, select
from sqlalchemy import delete

from src.database.models import Product, ProductEmbedding

from src.ecommerce_assistant.pg_vector_store.document_formatter import build_document_text


from tqdm import tqdm

MODEL = "BAAI/bge-small-en-v1.5"
DEVICE = "cuda"


def load_products(session: Session) -> list[Product]:
    return session.exec(select(Product)).all()

def build_documents_text(products):
    return [build_document_text(product) for product in products]


def build_embeddings(
    texts: list[str],
    embedding_model,
    batch_size: int = 256,
) -> list[list[float]]:
    """
    Build embeddings in batches.

    Args:
        texts: List of documents to embed.
        embedding_model: Embedding model with embed_documents().
        batch_size: Number of documents per batch.

    Returns:
        List of embedding vectors.
    """

    embeddings = []

    for i in tqdm(
        range(0, len(texts), batch_size),
        desc="Building embeddings",
        unit="batch",
    ):
        batch = texts[i : i + batch_size]

        embeddings.extend(embedding_model.embed_documents(batch))

    return embeddings

def delete_embeddings(session: Session):
    session.exec(delete(ProductEmbedding))
    session.commit()


def save_embeddings(
    session: Session,
    products: list[Product],
    embeddings: list[list[float]],
    texts: list[str],
):
    if not (len(products) == len(embeddings) == len(texts)):
        raise ValueError("products, embeddings and texts must have the same length.")

    rows = []

    for product, embedding, text in tqdm(
        zip(products, embeddings, texts),
        total=len(products),
        desc="Preparing embedding rows",
    ):
        rows.append(
            ProductEmbedding(
                product_id=product.id,
                chunk_text=text,
                embedding=embedding,
                embedding_model=MODEL,
            )
        )

    try:
        session.add_all(rows)
        session.commit()
    except Exception:
        session.rollback()
        raise
