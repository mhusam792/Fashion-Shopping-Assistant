# parser.py
from langchain_ollama import ChatOllama

from src.ecommerce_assistant.retrieval.prompts import SEARCH_FILTER_PROMPT
from src.ecommerce_assistant.retrieval.schemas import ProductSearchRequest

BASE_URL = "http://host.docker.internal:11434"


structured_llm = ChatOllama(
    model="qwen3:1.7b", temperature=0, base_url=BASE_URL
).with_structured_output(ProductSearchRequest)


def parse_query(query: str) -> ProductSearchRequest:
    return structured_llm.invoke(SEARCH_FILTER_PROMPT.format(query=query))
