from langchain_huggingface import HuggingFaceEmbeddings

DEVICE = "cuda"  # cpu
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"


def load_embedding_model() -> HuggingFaceEmbeddings:
    """
    Load the embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={
            "device": DEVICE,
        },
        encode_kwargs={
            "normalize_embeddings": True,
        },
    )
