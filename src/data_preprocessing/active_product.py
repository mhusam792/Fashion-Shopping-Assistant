import requests
from bs4 import BeautifulSoup
from src.data_preprocessing.utils import load_config
from pathlib import Path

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
