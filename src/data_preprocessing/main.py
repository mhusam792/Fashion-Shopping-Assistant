import argparse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

from src.data_preprocessing.active_product import (
    compare_url_name_color,
    is_active_product,
)
from src.data_preprocessing.data_cleaning import (
    drop_empty_rows,
    drop_duplicate_rows,
    add_price_columns,
    convert_sku_to_str,
    drop_category,
    parse_images_column,
)
from src.data_preprocessing.utils import (
    load_config,
    save_cleaned_data,
)


def parse_args():
    parser = argparse.ArgumentParser(description="ASOS data preprocessing pipeline")

    parser.add_argument(
        "--config",
        type=Path,
        default=Path("src/data_preprocessing/configs/config.yml"),
        help="Path to YAML config file",
    )

    parser.add_argument(
        "--validate-urls",
        action="store_true",
        help="Validate product URLs (default: disabled)",
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=20,
        help="Number of threads for URL validation",
    )

    parser.add_argument(
        "--output-path",
        type=Path,
        default=None,
        help="Path to save cleaned data (default: value from config.yml)",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    # ---------------- Load config ----------------
    config = load_config(args.config)

    data_path = config["DATA_PATH"]
    cleaned_data_path = (
        args.output_path
        if args.output_path is not None
        else Path(config["CLEANED_DATA_PATH"])
    )

    # ---------------- Load data ----------------
    df = pd.read_csv(data_path)

    # ---------------- Cleaning pipeline ----------------
    df_cleaned = (
        df.pipe(drop_empty_rows)
        .pipe(drop_duplicate_rows)
        .pipe(add_price_columns)
        .pipe(convert_sku_to_str)
        .pipe(drop_category)
        .pipe(parse_images_column)
    )

    # ---------------- Validate URLs ----------------
    # Optional URL validation
    if args.validate_urls:
        print("🔍 Validating URLs...")

        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            df_cleaned["is_active"] = list(
                executor.map(is_active_product, df_cleaned["url"])
            )

        # Getting all valid products that matchs it's url with (name & color)
        url_comparison_results = df.apply(compare_url_name_color, axis=1)
        url_comparison_results = pd.json_normalize(url_comparison_results)

        validated_urls = pd.concat([df, url_comparison_results], axis=1)

    else:
        print("⏭️  Skipping URL validation.")

    # ---------------- Save output ----------------
    save_cleaned_data(
        df=validated_urls,
        path=cleaned_data_path,
    )


if __name__ == "__main__":
    main()
