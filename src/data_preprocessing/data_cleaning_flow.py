from prefect import flow
from src.data_preprocessing.data_cleaning_tasks import (
    drop_empty_rows,
    drop_duplicate_rows,
    convert_sku_to_str,
    drop_category,
    add_price_columns,
    parse_images_column,
    extract_sizes,
    add_product_code,
)
from src.data_preprocessing.active_product import (
    validate_active_products,
    validate_url_name_and_color,
    extracting_valid_products,
)
from src.data_preprocessing.utils import load_config, load_dataset, save_cleaned_data

from typing import Optional, Literal
from pathlib import Path


@flow
def preprocess_data(
    config_path: Path | str,
    data_file_path: Optional[Path | str],
    read_data_file_type: Literal["csv", "pkl"],
    save_data_file_type: Literal["csv", "pkl"],
    output_path: Optional[Path | str] = None,
    workers: Optional[int] = 20,
    validate_urls: bool = False,
):
    config = load_config(config_path)

    data_path = data_file_path or config["DATA_PATH"]
    cleaned_data_path = output_path or config["CLEANED_DATA_PATH"]

    df = load_dataset(path=data_path, data_file_type=read_data_file_type).head(10)

    df = drop_empty_rows(df)

    df = drop_duplicate_rows(df)

    df = convert_sku_to_str(df)

    df = drop_category(df)

    df = add_price_columns(df)

    df = parse_images_column(df)

    df = extract_sizes(df)

    df = add_product_code(df)

    if validate_urls:

        df = validate_active_products(
            df,
            workers,
        )

        df = validate_url_name_and_color(df)
        df = extracting_valid_products(df)
    else:
        print("⏭️  Skipping URL validation.")

    save_cleaned_data(df, cleaned_data_path, data_file_type=save_data_file_type)
