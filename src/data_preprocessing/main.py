import argparse
from pathlib import Path

from src.data_preprocessing.prefect.flows import preprocess_data


def parse_args():
    parser = argparse.ArgumentParser(description="ASOS data preprocessing pipeline")

    parser.add_argument(
        "--config",
        type=Path,
        default=Path("src/data_preprocessing/configs/config.yml"),
        help="Path to YAML config file",
    )

    parser.add_argument(
        "--data-file-path",
        type=Path,
        default=None,
        help="Path to input CSV file (overrides DATA_PATH in config.yml)",
    )

    parser.add_argument(
        "--output-path",
        type=Path,
        default=None,
        help="Path to save cleaned data (overrides CLEANED_DATA_PATH in config.yml)",
    )

    parser.add_argument(
        "--validate-urls",
        action="store_true",
        help="Validate product URLs",
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=20,
        help="Number of threads used for URL validation",
    )

    parser.add_argument(
        "--read-data-file-type",
        type=str,
        default=None,
        choices=["csv", "pkl"],
        help=(
            "Input file type (overrides DATA_FILE_TYPE in config.yml). "
            "Supported values: csv, pkl"
        ),
    )

    parser.add_argument(
        "--save-data-file-type",
        type=str,
        default=None,
        choices=["csv", "pkl", "sql"],
        help=(
            "Input file type (overrides DATA_FILE_TYPE in config.yml). "
            "Supported values: csv, pkl"
        ),
    )

    return parser.parse_args()


def main():
    args = parse_args()

    preprocess_data(
        config_path=args.config,
        data_file_path=args.data_file_path,
        read_data_file_type=args.read_data_file_type,
        save_data_file_type=args.save_data_file_type,
        output_path=args.output_path,
        validate_urls=args.validate_urls,
        workers=args.workers,
    )


if __name__ == "__main__":
    main()
