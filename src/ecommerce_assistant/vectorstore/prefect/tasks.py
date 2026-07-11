from langchain_chroma import Chroma

from prefect import task
from prefect.cache_policies import NO_CACHE

import pandas as pd

from src.ecommerce_assistant.utils import load_dataset
from src.ecommerce_assistant.vectorstore.chroma_db import (
    generate_embeddings,
    load_vector_store,
    reset_vector_database,
)
from src.ecommerce_assistant.vectorstore.document_builder import build_document
from langchain_core.documents import Document

from pathlib import Path

from typing import Literal


@task
def load_dataset_task(
    path: str | Path,
    data_file_type: Literal["csv", "pkl"] = "pkl",
) -> pd.DataFrame | ValueError:
    return load_dataset(path=path, data_file_type=data_file_type)


@task
def build_documents(df: pd.DataFrame) -> list[Document]:
    """
    Convert the entire dataframe into LangChain Documents.
    """

    print("Building LangChain Documents...")

    documents = [build_document(row) for _, row in df.iterrows()]

    print(f"{len(documents)} documents created.")

    return documents


@task
def reset_vector_db(persist_directory: str | Path):
    reset_vector_database(persist_directory=persist_directory)


@task
def load_vector_db(persist_directory: str | Path, model: str, device: str):
    return load_vector_store(
        persist_directory=persist_directory, model=model, device=device
    )


@task(cache_policy=NO_CACHE)
def generate_embedding(
    vector_db: Chroma, documents: list[Document], batch_size: int = 1000
):
    generate_embeddings(vector_db=vector_db, documents=documents, batch_size=batch_size)
