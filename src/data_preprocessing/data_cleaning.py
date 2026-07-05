import re
import ast

import pandas as pd


def drop_empty_rows(df):
    return df.dropna(how="all")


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


def add_price_columns(df):
    df = df.copy()
    df[["price_type", "price_value"]] = df["price"].apply(parse_price).apply(pd.Series)
    return df


def convert_sku_to_str(df):
    df = df.copy()
    df["sku"] = df["sku"].astype("Int64").astype(str)
    return df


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


def parse_images_column(df):
    df = df.copy()
    df["images"] = df["images"].apply(parse_images)
    return df
