from pathlib import Path
import yaml

import pandas as pd
from typing import Literal


def load_config(path: str | Path) -> dict:
    path = Path(path)

    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def load_dataset(
    path: str | Path, data_file_type: Literal["csv", "pkl"] = "pkl"
) -> pd.DataFrame:
    path = Path(path)
    if data_file_type == "csv":
        print("Loading CSV file...")
        return pd.read_csv(filepath_or_buffer=path)
    if data_file_type == "pkl":
        print("Loading PKL file...")
        return pd.read_pickle(filepath_or_buffer=path)


def save_cleaned_data(
    df: pd.DataFrame, path: str | Path, data_file_type: Literal["csv", "pkl"] = "pkl"
):

    path = Path(path)

    if data_file_type == "csv":
        print("Saving CSV file...")
        return df.to_csv(path_or_buf=path, index=False)
    if data_file_type == "pkl":
        print("Saving PKL file...")
        return df.to_pickle(path=path)
