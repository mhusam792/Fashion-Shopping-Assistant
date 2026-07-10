import re
import ast

import pandas as pd

from prefect import task


@task
def drop_empty_rows(df):
    return df.dropna(how="all")


@task
def drop_duplicate_rows(df):
    return df.drop_duplicates()


def parse_price(price):
    """
    Examples:
        55.00       -> ('regular', 55.00)
        Now 72.00   -> ('sale', 72.00)
        From 42.50  -> ('starting_from', 42.50)
    """
    price = str(price).strip()

    if price.startswith("Now"):
        price_type = "sale"

    elif price.startswith("From"):
        price_type = "starting_from"

    else:
        price_type = "regular"

    price_value = float(re.search(r"\d+\.\d+", price).group())

    return price_type, price_value


@task
def add_price_columns(df):
    df = df.copy()
    df[["price_type", "price_value"]] = df["price"].apply(parse_price).apply(pd.Series)
    return df


@task
def convert_sku_to_str(df):
    df = df.copy()
    df["sku"] = df["sku"].astype("Int64").astype(str)
    return df


@task
def drop_category(df):
    return df.drop(columns=["category"], errors="ignore")


def parse_images(images):
    """
    Convert string representation of a list into
    a list with duplicated URLs removed while
    preserving order.
    """
    if pd.isna(images):
        return []

    if isinstance(images, str):
        images = ast.literal_eval(images)

    # Remove duplicates while preserving order
    return list(dict.fromkeys(images))


@task
def parse_images_column(df):
    df = df.copy()
    df["images"] = df["images"].apply(parse_images)
    return df


def normalize_sizes(size_text: str) -> dict:
    """
    Extract available global sizes and UK sizes from ASOS size strings.

    Supported formats:
    ------------------
    XS - UK 6,S - UK 8-10,M - UK 12-14
    UK 4,UK 6,UK 8,UK 10
    UK 6 - £42.50
    XS - Chest 33-35 - £55.00
    XL - UK 20-22 - Out of stock

    Returns:
    --------
    {
        "available_global_sizes": [...],
        "available_uk_sizes": [...]
    }
    """

    if pd.isna(size_text):
        return {
            "available_global_sizes": [],
            "available_uk_sizes": [],
        }

    global_sizes = []
    uk_sizes = []

    for item in size_text.split(","):

        item = item.strip()

        # Ignore unavailable sizes
        if "out of stock" in item.lower():
            continue

        # Global size
        global_match = re.search(
            r"^(XXXS|XXS|XS|S|M|L|XL|XXL|XXXL)",
            item,
            flags=re.IGNORECASE,
        )

        if global_match:
            size = global_match.group(1).upper()

            if size not in global_sizes:
                global_sizes.append(size)

        # UK Size
        uk_match = re.search(
            r"UK\s*\d+(?:-\d+)?",
            item,
            flags=re.IGNORECASE,
        )

        if uk_match:
            uk = uk_match.group().upper()

            if uk not in uk_sizes:
                uk_sizes.append(uk)

    return {
        "available_global_sizes": global_sizes,
        "available_uk_sizes": uk_sizes,
    }


@task
def extract_sizes(df):

    sizes = df["size"].apply(normalize_sizes)

    sizes = pd.json_normalize(sizes)

    return pd.concat([df, sizes], axis=1)


def extract_product_code(text: str) -> str | None:
    """
    Extract the ASOS product code from the description.

    Args:
        text: Raw product description.

    Returns:
        Product code if found, otherwise None.
    """
    if not text:
        return None

    match = re.search(
        r"Product\s*Code:\s*(\d+)",
        text,
        flags=re.IGNORECASE,
    )

    return match.group(1) if match else None


@task
def add_product_code(df):
    df["product_code"] = df.description.apply(extract_product_code)
    return df
