from prefect import flow

from src.ecommerce_assistant.utils import load_config
from src.ecommerce_assistant.vectorstore.prefect.tasks import (
    load_dataset_task,
    build_documents,
    reset_vector_db,
    load_vector_db,
    generate_embedding,
)


from pathlib import Path
from typing import Literal, Optional


@flow(name="build-vector-db")
def build_vector_db_flow(
    config_path: Path | str,
    data_file_path: str | Path,
    embedding_model: Optional[str],
    device: Optional[str],
    data_file_type: Literal["csv", "pkl"] = "pkl",
    persist_directory: str | Path = "data/vector_db",
    overwrite: bool = False,
    batch_size: int = 1000,
):
    config = load_config(config_path)

    DATA_PATH = data_file_path or config["DATA_PATH"]
    VECTOR_DB_PRESIST_DIR = persist_directory or config["PERSIST_DIRECTORY"]
    EMBEDDING_MODEL = embedding_model or config["EMBEDDING_MODEL"]
    DEVICE = device or config["DEVICE"]

    df = load_dataset_task(
        path=DATA_PATH,
        data_file_type=data_file_type,
    )

    documents = build_documents(df)

    if overwrite:
        reset_vector_db(
            persist_directory=VECTOR_DB_PRESIST_DIR,
        )

    vector_store = load_vector_db(
        persist_directory=persist_directory, model=EMBEDDING_MODEL, device=DEVICE
    )

    generate_embedding(
        vector_db=vector_store,
        documents=documents,
        batch_size=batch_size,
    )
