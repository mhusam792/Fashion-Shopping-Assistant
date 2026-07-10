import ast
import re

import pandas as pd
from langchain_core.documents import Document


def clean_text(text: str) -> str:
    """
    Improve readability of ASOS product descriptions.
    """

    if not text:
        return ""

    # Remove Product Code
    text = re.sub(
        r"Product\s*Code:\s*\d+",
        "",
        text,
        flags=re.IGNORECASE,
    )

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    keywords = [
        "Low-key",
        "Notch",
        "Button",
        "Zip",
        "Tie",
        "Regular",
        "Slim",
        "Relaxed",
        "Oversized",
        "Crew",
        "Round",
        "Square",
        "V-neck",
        "Long",
        "Short",
        "Sleeveless",
        "Floral",
        "Plain",
        "Stretch",
        "Main:",
    ]

    for keyword in keywords:
        text = re.sub(
            rf"(?<!\n)({re.escape(keyword)})",
            r"\n\1",
            text,
            flags=re.IGNORECASE,
        )

    return text.strip()


def format_description(description: str) -> str:
    """
    Convert the JSON-like description into a readable document.
    """

    if pd.isna(description):
        return ""

    if isinstance(description, str):
        description = ast.literal_eval(description)

    sections = []

    for item in description:
        for title, content in item.items():
            if title in ["Size & Fit"]:
                continue
            sections.append(f"{title}:\n{clean_text(content)}")

    return "\n\n".join(sections)


def build_document(row: pd.Series) -> Document:
    """
    Convert one product row into a LangChain Document.
    """

    page_content = f"""
Product Name:
{row["name"]}

Description:
{format_description(row["description"])}
""".strip()

    global_sizes = row[
        "available_global_sizes"
    ]  # -> Need to change when using pgvector instead of chromadb
    uk_sized = row[
        "available_uk_sizes"
    ]  # -> Need to change when using pgvector instead of chromadb
    metadata = {
        "sku": row["sku"],
        "color": row["color"],
        "price_value": row["price_value"],
        "is_active": bool(row["is_active"]),
        "is_valid": bool(row["is_valid"]),
        "available_global_sizes": (
            global_sizes if global_sizes else None
        ),  # -> Need to change when using pgvector instead of chromadb
        "available_uk_sizes": (
            uk_sized if uk_sized else None
        ),  # -> Need to change when using pgvector instead of chromadb
        "product_code": row["product_code"],
    }

    return Document(
        page_content=page_content,
        metadata=metadata,
    )


def build_documents(df: pd.DataFrame) -> list[Document]:
    """
    Convert the entire dataframe into LangChain Documents.
    """

    return [build_document(row) for _, row in df.iterrows()]
