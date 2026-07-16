from prefect import flow
from sqlmodel import Session

from src.data.database.session import engine

from src.data.vector_store.prefect.tasks import (
    load_embedding_model_task,
    load_products_task,
    build_document_texts_task,
    build_embeddings_task,
    delete_embeddings_task,
    save_embeddings_task,
)


@flow(name="build-product-embeddings")
def build_product_embeddings_flow(
    embedding_model: str = "BAAI/bge-small-en-v1.5",
    device: str = "cuda",
    batch_size: int = 256,
    overwrite: bool = True,
):
    model = load_embedding_model_task(
        model=embedding_model,
        device=device,
    )

    with Session(engine) as session:

        products = load_products_task(session)

        texts = build_document_texts_task(products)

        embeddings = build_embeddings_task(
            texts=texts,
            embedding_model=model,
            batch_size=batch_size,
        )

        if overwrite:
            delete_embeddings_task(session)

        save_embeddings_task(
            session=session,
            products=products,
            embeddings=embeddings,
            texts=texts,
            embedding_model=embedding_model
        )