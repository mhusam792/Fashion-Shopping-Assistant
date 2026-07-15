# service.py
from src.ecommerce_assistant.retrieval.parser import parse_query
from src.ecommerce_assistant.retrieval.retriever import PGVectorRetriever
from src.ecommerce_assistant.retrieval.formatter import format_search_results


class ProductSearchService:

    def __init__(self, retriever: PGVectorRetriever):
        self.retriever = retriever

    def search(
        self,
        query: str,
        top_k: int = 10,
    ) -> str:

        request = parse_query(query)

        responses = []

        for filters in request.products:

            results = self.retriever.retrieve(
                filters=filters,
                top_k=top_k,
            )

            responses.append(
                format_search_results(
                    filters=filters,
                    results=results,
                )
            )

        return "\n\n".join(responses)
