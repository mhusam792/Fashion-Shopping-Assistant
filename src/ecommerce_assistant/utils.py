import pandas as pd
import ast


def load_products(csv_path: str) -> pd.DataFrame:
    """
    Load the curated products dataset.
    """

    df = pd.read_csv(csv_path)
    df.drop_duplicates(inplace=True)

    # Restore list columns
    list_columns = [
        "available_global_sizes",
        "available_uk_sizes",
        "images",
    ]

    for column in list_columns:
        df[column] = df[column].apply(ast.literal_eval)
        # if column == "images":
        #     continue
        # df[column] = df[column].apply(lambda x: ", ".join(x))
    # SKU should always be a string
    df["sku"] = df["sku"].astype(str)

    return df
