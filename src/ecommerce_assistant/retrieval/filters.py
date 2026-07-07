from typing import Optional

import pandas as pd
from langchain_core.tools import tool

from retrieval.loader import load_products

DATA_PATH = "../data/processed/products_asos_curated_v2.csv"

df = load_products(DATA_PATH)


def filter_by_color(df: pd.DataFrame, color: str) -> pd.DataFrame:
    return df[df["color"].str.lower() == color.lower()]


def filter_by_price(df: pd.DataFrame, max_price: float) -> pd.DataFrame:
    return df[df["price_value"] <= max_price]


def filter_by_size(df: pd.DataFrame, size: str) -> pd.DataFrame:
    size = size.upper()

    return df[
        df["available_uk_sizes"].apply(lambda sizes: size in sizes)
        | df["available_global_sizes"].apply(lambda sizes: size in sizes)
    ]


@tool
def search_products(
    color: Optional[str] = None,
    max_price: Optional[float] = None,
    size: Optional[str] = None,
) -> list[dict]:
    """
    Search products using structured filters.

    Args:
        color: Product color (e.g. BLACK, BLUE, WHITE).
        max_price: Maximum allowed price.
        size: UK or global size (e.g. UK 10, M, XL).

    Returns:
        List of matching products.
    """

    filtered_df = df.copy()

    if color:
        filtered_df = filter_by_color(filtered_df, color)

    if max_price is not None:
        filtered_df = filter_by_price(filtered_df, max_price)

    if size:
        filtered_df = filter_by_size(filtered_df, size)

    return filtered_df.head(10).to_dict(orient="records")