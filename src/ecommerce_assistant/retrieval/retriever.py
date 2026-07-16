# retriever.py
from sqlmodel import Session, select

from src.data.database.models import Product, ProductEmbedding
from sqlalchemy import or_

from src.ecommerce_assistant.retrieval.schemas import ProductSearchRequest


class PGVectorRetriever:

    def __init__(
        self,
        engine,
        embedding_model,
    ):
        self.engine = engine
        self.embedding_model = embedding_model

    def retrieve(
        self,
        filters: ProductSearchRequest,
        top_k: int = 20,
    ):

        query_embedding = self.embedding_model.embed_query(filters.semantic_query)
        with Session(self.engine) as session:
            stmt = select(ProductEmbedding, Product).join(Product)

            if filters.colors:
                stmt = stmt.where(
                    or_(
                        *[Product.color.ilike(f"%{color}%") for color in filters.colors]
                    )
                )

            if filters.uk_sizes:
                stmt = stmt.where(
                    or_(
                        *[
                            Product.available_uk_sizes.contains([size])
                            for size in filters.uk_sizes
                        ]
                    )
                )

            if filters.global_sizes:
                stmt = stmt.where(
                    or_(
                        *[
                            Product.available_global_sizes.contains([size])
                            for size in filters.global_sizes
                        ]
                    )
                )

            if filters.min_price is not None:
                stmt = stmt.where(Product.price_value >= filters.min_price)

            if filters.max_price is not None:
                stmt = stmt.where(Product.price_value <= filters.max_price)

            stmt = stmt.order_by(
                ProductEmbedding.embedding.cosine_distance(query_embedding)
            ).limit(top_k)

            return session.exec(stmt).all()
