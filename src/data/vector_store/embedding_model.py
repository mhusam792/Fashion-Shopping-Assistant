# embedding_mode.py
from langchain_huggingface import HuggingFaceEmbeddings


def load_embedding_model(model: str, device: str) -> HuggingFaceEmbeddings:
    """
    Load the embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=model,
        model_kwargs={
            "device": device,
        },
        encode_kwargs={
            "normalize_embeddings": True,
        },
    )
