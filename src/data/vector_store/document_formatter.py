# document_builder.py
import ast
import re

import pandas as pd

from src.data.database.models import Product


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


def build_document_text(product: Product) -> str:
    return f"""
Product Name:
{product.name}

Description:
{format_description(product.description)}
""".strip()
