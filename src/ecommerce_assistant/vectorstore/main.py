import argparse
from pathlib import Path

from src.ecommerce_assistant.vectorstore.prefect.flows import (
    build_vector_db_flow,
)


def parse_args():
    parser = argparse.ArgumentParser(description="Build Chroma Vector Database")

    parser.add_argument(
        "--config",
        type=Path,
        default=Path("src/ecommerce_assistant/configs/config.yml"),
        help="Path to YAML config file",
    )

    parser.add_argument(
        "--data-file-path",
        type=Path,
        required=True,
        help="Path to the processed dataset (overrides DATA_PATH in config.yml)",
    )

    parser.add_argument(
        "--embedding-model",
        type=str,
        default="BAAI/bge-small-en-v1.5",
        help="Path to YAML config file",
    )

    parser.add_argument(
        "--device",
        type=str,
        default="cuda",
        choices=["cpu", "cuda"],
        help="Setting the processing device (overrides DEVICE in config.yml)",
    )

    parser.add_argument(
        "--data-file-type",
        type=str,
        default="pkl",
        choices=["csv", "pkl"],
        help="Dataset file type.",
    )

    parser.add_argument(
        "--persist-directory",
        type=Path,
        default=Path("../../data/vector_db"),
        help="Directory where the vector database will be stored.",
    )

    parser.add_argument(
        "--batch-size",
        type=int,
        default=1000,
        help="Embedding batch size.",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Delete the existing vector database before building.",
    )

    return parser.parse_args()


def main():

    args = parse_args()

    build_vector_db_flow(
        config_path=args.config,
        data_file_path=args.data_file_path,
        data_file_type=args.data_file_type,
        persist_directory=args.persist_directory,
        overwrite=args.overwrite,
        batch_size=args.batch_size,
        embedding_model=args.embedding_model,
        device=args.device,
    )


if __name__ == "__main__":
    main()
