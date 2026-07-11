from pathlib import Path
from typing import Literal

import pandas as pd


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
