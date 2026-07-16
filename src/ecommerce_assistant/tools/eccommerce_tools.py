from langchain_core.tools import tool

from sqlmodel import Session
from src.data.database.session import engine

from src.data.vector_store.embedding_model import load_embedding_model
from src.ecommerce_assistant.retrieval.retriever import PGVectorRetriever
from src.ecommerce_assistant.retrieval.service import ProductSearchService

import torch

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"


# session = Session(engine)

retriever = PGVectorRetriever(
    engine=engine,
    embedding_model=load_embedding_model(model=EMBEDDING_MODEL, device=DEVICE),
)

product_search_service = ProductSearchService(
    retriever=retriever,
)


@tool
def search_products(query: str) -> str:
    """
    Search products from the vector database.
    """

    return product_search_service.search(query)
