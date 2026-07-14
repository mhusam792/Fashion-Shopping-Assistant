import argparse

from src.ecommerce_assistant.pg_vector_store.prefect.flows import (
    build_product_embeddings_flow,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Build PostgreSQL pgvector embeddings"
    )

    parser.add_argument(
        "--embedding-model",
        type=str,
        default="BAAI/bge-small-en-v1.5",
        help="Embedding model name.",
    )

    parser.add_argument(
        "--device",
        type=str,
        default="cuda",
        choices=["cpu", "cuda"],
        help="Embedding device.",
    )

    parser.add_argument(
        "--batch-size",
        type=int,
        default=256,
        help="Embedding batch size.",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Delete existing embeddings before saving new ones.",
    )

    return parser.parse_args()


def main():

    args = parse_args()

    build_product_embeddings_flow(
        embedding_model=args.embedding_model,
        device=args.device,
        batch_size=args.batch_size,
        overwrite=args.overwrite,
    )


if __name__ == "__main__":
    main()