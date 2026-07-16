# formatter.py
from src.data.database.models import Product
from src.ecommerce_assistant.retrieval.schemas import ProductSearchFilter


def format_search_header(filters: ProductSearchFilter) -> str:
    """
    Format the search filters into a readable header.
    """

    parts = [f"Results for: {filters.semantic_query}"]

    if filters.colors:
        parts.append(f"Color: {', '.join(filters.colors)}")

    if filters.uk_sizes:
        parts.append(f"UK Size: {', '.join(filters.uk_sizes)}")

    if filters.global_sizes:
        parts.append(f"Global Size: {', '.join(filters.global_sizes)}")

    if filters.min_price is not None:
        parts.append(f"Min Price: £{filters.min_price:g}")

    if filters.max_price is not None:
        parts.append(f"Max Price: £{filters.max_price:g}")

    return " | ".join(parts)


def format_product(product: Product) -> str:
    """
    Format a single product.
    """

    return f"""
Product: {product.name}
Color: {product.color}
Price: {product.price}
UK Sizes: {product.available_uk_sizes}
Global Sizes: {product.available_global_sizes}
URL: {product.url}
""".strip()


def format_products(products: list[tuple]) -> str:
    """
    Format a list of retrieved products.
    """

    if not products:
        return "No matching products found."

    return "\n\n".join(format_product(product) for _, product in products)


def format_search_results(
    filters: ProductSearchFilter,
    results: list[tuple],
) -> str:
    """
    Format the complete search results for a single product request.
    """

    return "\n".join(
        [
            format_search_header(filters),
            "-" * 80,
            format_products(results),
        ]
    )
