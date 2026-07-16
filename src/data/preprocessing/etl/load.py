from pathlib import Path
from typing import Literal

import pandas as pd

from src.data.database.init_db import init_db
from src.data.database.session import engine
from src.data.database.models import Product

from sqlmodel import Session


def save_dataset(
    df: pd.DataFrame,
    path: str | Path,
    data_file_type: Literal["csv", "pkl"] = "pkl",
):

    path = Path(path)

    if data_file_type == "csv":
        print("Saving CSV...")
        df.to_csv(path, index=False)

    elif data_file_type == "pkl":
        print("Saving Pickle...")
        df.to_pickle(path)

    else:
        raise ValueError(f"Unsupported file type: {data_file_type}")


def load_dataframe_to_postgres(
    df: pd.DataFrame,
    batch_size: int = 1000,
) -> None:
    """
    Load a pandas DataFrame into the products table using SQLModel.

    Args:
        df: DataFrame containing product data.
        batch_size: Number of rows inserted per transaction.
    """

    init_db()

    records = df.to_dict(orient="records")

    with Session(engine) as session:
        for start in range(0, len(records), batch_size):
            batch = [
                Product.model_validate(record)
                for record in records[start : start + batch_size]
            ]

            session.add_all(batch)
            session.commit()

            print(f"Inserted {start + len(batch):,}/{len(records):,} rows")
