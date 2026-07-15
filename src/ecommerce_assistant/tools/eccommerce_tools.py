from langchain_core.tools import tool

from sqlmodel import Session
from src.database.session import engine

from src.ecommerce_assistant.pg_vector_store.embedding_model import load_embedding_model
from src.ecommerce_assistant.retrieval.retriever import PGVectorRetriever
from src.ecommerce_assistant.retrieval.service import ProductSearchService

DEVICE = "cuda"  # cpu
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"


session = Session(engine)

retriever = PGVectorRetriever(
    session=session,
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
