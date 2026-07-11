# retriever.py
from langchain_chroma import Chroma

from src.ecommerce_assistant.vectorstore.chroma_db import load_vector_store

# from src.ecommerce_assistant.utils import load_config

# config = load_config(path="src/ecommerce_assistant/configs/config.yml")

PERSIST_DIRECTORY = "../../data/vector_db"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
DEVICE = "cuda"


class ProductRetriever:

    def __init__(self):
        self.vector_store: Chroma = load_vector_store(
            persist_directory=PERSIST_DIRECTORY,
            model=EMBEDDING_MODEL,
            device=DEVICE,
        )

    def retrieve(
        self,
        query: str,
        filters: dict | None = None,
        k: int = 10,
    ):
        docs = self.vector_store.similarity_search(
            query=query,
            k=k,
            filter=filters,
        )

        unique_docs = {}
        for doc in docs:
            sku = doc.metadata["sku"]
            if sku not in unique_docs:
                unique_docs[sku] = doc

        return list(unique_docs.values())
