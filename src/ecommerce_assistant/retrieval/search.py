from typing import Optional

import pandas as pd

from src.ecommerce_assistant.utils import load_dataset
from src.ecommerce_assistant.vectorstore.retriever import ProductRetriever


class ProductSearch:
    """
    Product search service.

    Flow:
        User Query
            ↓
        Build metadata filter
            ↓
        Chroma similarity search
            ↓
        Extract SKUs
            ↓
        Lookup products in DataFrame
            ↓
        Preserve retrieval ranking
            ↓
        Return DataFrame
    """

    def __init__(self, data_path: str):
        self.df = load_dataset(data_path)
        self.retriever = ProductRetriever()

    def _build_metadata_filter(
        self,
        color: str | None,
        size: str | None,
        max_price: float | None,
    ) -> dict | None:

        conditions = []

        if color:
            conditions.append({"color": color})

        if max_price is not None:
            conditions.append({"price_value": {"$lte": max_price}})

        if size:
            conditions.append({"available_uk_sizes": {"$contains": size}})

        if not conditions:
            return None

        if len(conditions) == 1:
            return conditions[0]

        return {"$and": conditions}

    def search(
        self,
        query: str,
        color: Optional[str] = None,
        size: Optional[str] = None,
        max_price: Optional[float] = None,
        top_k: int = 10,
    ) -> pd.DataFrame:

        metadata_filter = self._build_metadata_filter(
            color=color,
            size=size,
            max_price=max_price,
        )

        docs = self.retriever.retrieve(
            query=query,
            filters=metadata_filter if metadata_filter else None,
            k=top_k,
        )

        if not docs:
            return pd.DataFrame(columns=self.df.columns)

        sku_order = [doc.metadata["sku"] for doc in docs]

        products = self.df[self.df["sku"].isin(sku_order)].copy()

        rank = {sku: idx for idx, sku in enumerate(sku_order)}

        products["rank"] = products["sku"].map(rank)

        products = (
            products.sort_values("rank").drop(columns="rank").reset_index(drop=True)
        )

        return products
