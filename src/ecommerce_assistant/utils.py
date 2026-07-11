from pathlib import Path
from typing import Literal

import pandas as pd

import yaml


def load_dataset(
    path: str | Path,
    data_file_type: Literal["csv", "pkl"] = "pkl",
) -> pd.DataFrame | ValueError:

    path = Path(path)

    if data_file_type == "csv":
        print("Loading CSV...")
        return pd.read_csv(path)

    if data_file_type == "pkl":
        print("Loading Pickle...")
        return pd.read_pickle(path)

    raise ValueError(f"Unsupported file type: {data_file_type}")


def load_config(path: str | Path) -> dict:
    path = Path(path)

    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)
