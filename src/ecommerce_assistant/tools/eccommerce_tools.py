# eccommerce_tools.py
from typing import Optional

from langchain_core.tools import tool

from src.ecommerce_assistant.retrieval.search import ProductSearch

DATA_PATH = "../data/processed/final_curated_data.pkl"

search_engine = ProductSearch(data_path=DATA_PATH)


@tool
def search_products(
    query: str,
    color: Optional[str] = None,
    size: Optional[str] = None,
    max_price: Optional[float] = None,
):
    """
    Search products using semantic retrieval and metadata filtering.

    This tool searches the product catalog using vector similarity
    over product names and descriptions, then applies optional
    metadata filters such as color, size, and maximum price.

    Args:
        query: User search query describing the desired product.
        color: Product color to filter by (e.g., "BLACK", "BLUE", "WHITE").
        size: Product size to filter by (e.g., "UK 10", "M", "XL").
        max_price: Maximum product price allowed.

    Returns:
        List[dict]: A list of matching products sorted by relevance.
    """

    return search_engine.search(
        query=query,
        color=color,
        size=size,
        max_price=max_price,
    ).to_dict("records")


@tool
def get_product_details(product_code: str):
    """
    Retrieve complete information for a specific product.

    Looks up a product using its product_code and returns all available
    attributes stored in the catalog.

    Args:
        product_code: Unique product product_code.

    Returns:
        dict: Product information including name, description,
            sizes, price, color, images, and product URL.
    """

    product = search_engine.df[search_engine.df["product_code"] == str(product_code)]

    if product.empty:
        return {"error": "Product not found."}

    return product.iloc[0].to_dict()


@tool
def compare_products(
    product_code_1: str,
    product_code_2: str,
):
    """
    Compare two products side by side.

    Retrieves the selected products and returns key attributes
    that can help customers make a purchasing decision.

    Args:
        product_code_1: product_code of the first product.
        product_code_2: product_code of the second product.

    Returns:
        List[dict]: Comparison data for both products including
            name, color, price, available sizes, and URL.
    """

    products = search_engine.df[
        search_engine.df["product_code"].isin(
            [str(product_code_1), str(product_code_2)]
        )
    ]

    if len(products) != 2:
        return {"error": "One or both products were not found."}

    columns = [
        "name",
        "price_value",
        "color",
        "available_uk_sizes",
        "available_global_sizes",
        "url",
        "product_code",
    ]

    return products[columns].to_dict("records")
