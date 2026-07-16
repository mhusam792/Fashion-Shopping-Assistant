from prefect import task
import pandas as pd

from src.data.preprocessing.etl.load import load_dataframe_to_postgres

from concurrent.futures import ThreadPoolExecutor

from src.data.preprocessing.etl.transform.basic_transform import (
    parse_price,
    parse_images,
    normalize_sizes,
    extract_product_code,
)
from src.data.preprocessing.etl.transform.url_validator_transform import (
    compare_url_name_color,
    is_active_product,
)


@task
def drop_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(how="all")


@task
def drop_duplicate_rows(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates()


@task
def add_price_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df[["price_type", "price_value"]] = df["price"].apply(parse_price).apply(pd.Series)
    return df


@task
def convert_sku_to_str(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["sku"] = df["sku"].astype("Int64").astype(str)
    return df


@task
def drop_category(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop(columns=["category"], errors="ignore")


@task
def parse_images_column(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["images"] = df["images"].apply(parse_images)
    return df


@task
def extract_sizes(df: pd.DataFrame) -> pd.DataFrame:

    sizes = df["size"].apply(normalize_sizes)

    sizes = pd.json_normalize(sizes)

    return pd.concat([df, sizes], axis=1)


@task
def add_product_code(df: pd.DataFrame) -> pd.DataFrame:
    df["product_code"] = df.description.apply(extract_product_code)
    return df


@task
def validate_url_name_and_color(df: pd.DataFrame) -> pd.DataFrame:
    # Getting all valid products that matchs it's url with (name & color)
    print("🔍 Comparing between url, product-name, and color...")

    url_comparison_results = df.apply(compare_url_name_color, axis=1)
    url_comparison_results = pd.json_normalize(url_comparison_results)

    return pd.concat([df, url_comparison_results], axis=1)


@task
def extracting_valid_products(df: pd.DataFrame) -> pd.DataFrame:
    df = df[(df.is_valid) & (df.is_active)]
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset="sku", inplace=True)
    return df


@task
def validate_active_products(df: pd.DataFrame, workers) -> pd.DataFrame:
    print("🔍 Validating URLs...")

    with ThreadPoolExecutor(max_workers=workers) as executor:
        df["is_active"] = list(executor.map(is_active_product, df["url"]))
        return df


@task
def load_df_to_postgres(
    df: pd.DataFrame,
    batch_size: int = 1000,
) -> None:
    load_dataframe_to_postgres(
        df=df,
        batch_size=batch_size,
    )
