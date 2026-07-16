from prefect import task
from prefect.cache_policies import NO_CACHE

from sqlmodel import Session

from src.data.vector_store.embedding_pipeline import (
    load_products,
    build_embeddings,
    save_embeddings,
    delete_embeddings,
    build_documents_text,
)

from src.data.vector_store.embedding_model import (
    load_embedding_model,
)


@task
def load_embedding_model_task(model: str, device: str):
    return load_embedding_model(
        model=model,
        device=device,
    )


@task(cache_policy=NO_CACHE)
def load_products_task(session: Session):
    return load_products(session)


@task
def build_document_texts_task(products):
    return build_documents_text(products=products)


@task
def build_embeddings_task(
    texts,
    embedding_model,
    batch_size: int = 256,
):
    return build_embeddings(
        texts=texts,
        embedding_model=embedding_model,
        batch_size=batch_size,
    )


@task(cache_policy=NO_CACHE)
def delete_embeddings_task(session: Session):
    delete_embeddings(session=session)


@task(cache_policy=NO_CACHE)
def save_embeddings_task(
    session: Session,
    products,
    embeddings,
    texts,
    embedding_model
):
    save_embeddings(
        session=session,
        products=products,
        embeddings=embeddings,
        texts=texts,
        embedding_model=embedding_model
    )
