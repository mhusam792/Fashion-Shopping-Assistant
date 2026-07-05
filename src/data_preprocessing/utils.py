from pathlib import Path
import yaml

import pandas as pd


def load_config(path: str | Path) -> dict:
    path = Path(path)

    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def save_cleaned_data(df: pd.DataFrame, path: str | Path):

    path = Path(path)
    df.to_csv(path, index=False)
    print("Saved Data Successfully ✅")
