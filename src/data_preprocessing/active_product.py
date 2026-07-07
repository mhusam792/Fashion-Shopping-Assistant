import requests
from bs4 import BeautifulSoup
from src.data_preprocessing.utils import load_config
from pathlib import Path
import re
from urllib.parse import urlparse, parse_qs, unquote

config = load_config(Path("src/data_preprocessing/configs/config.yml"))

# Reuse the same TCP connection
session = requests.Session()

session.headers.update({"User-Agent": config["USER_AGENT"]})


def is_active_product(url: str, timeout: int = 10) -> bool:
    """
    Check whether an ASOS product page is still active.

    Returns:
        True  -> product exists
        False -> product removed / unavailable / page not found
    """

    try:
        response = session.get(url, timeout=timeout)

        # HTTP errors
        if response.status_code != 200:
            return False

        soup = BeautifulSoup(response.text, "html.parser")

        page_text = soup.get_text(" ", strip=True).lower()

        unavailable_messages = [
            "product no longer available",
            "sorry, this product is unavailable",
            "this product is unavailable",
            "page not found",
            "404",
        ]

        return not any(msg in page_text for msg in unavailable_messages)

    except requests.RequestException:
        return False


## Checking if url are related to product_name, color & description
def normalize_text(text: str) -> str:
    """
    Normalize text for comparison.
    """
    text = text.lower()
    text = text.replace("-", " ")
    text = text.replace("&", "and")
    text = re.sub(r"[^a-z0-9 ]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def compare_url_name_color(row):
    """
    Compare URL slug with product name and color.

    Returns:
        {
            "url_name": ...,
            "name_match": bool,
            "color_match": bool,
            "is_valid": bool
        }
    """
    # ---------------- Extract slug ----------------
    path = unquote(urlparse(row["url"]).path)

    slug = path.split("/prd/")[0].split("/")[-1]
    slug = normalize_text(slug)

    # ---------------- Normalize product name ----------------
    product_name = normalize_text(row["name"])

    # ---------------- Name comparison ----------------
    name_match = slug == product_name

    # ---------------- Extract color from URL ----------------
    query = parse_qs(urlparse(row["url"]).query)

    url_color = query.get("clr", [""])[0]
    url_color = normalize_text(url_color)

    dataset_color = normalize_text(str(row["color"]))

    color_match = url_color == dataset_color

    return {
        "url_name": slug,
        "name_match": name_match,
        "color_match": color_match,
        "is_valid": name_match and color_match,
    }
