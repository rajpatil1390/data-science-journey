"""
Functions for loading the avocado dataset.
"""

import pandas as pd

from src.config import DATA_PATH


def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    """
    Load the avocado dataset from a CSV file.

    Arguments:
        path: path to the avocado.csv file. Defaults to data/avocado.csv.

    Returns:
        A pandas DataFrame with the raw avocado data.
    """
    df = pd.read_csv(path)
    return df


if __name__ == "__main__":
    # Quick sanity check: run `python -m src.data_loader`
    data = load_data()
    print(f"Loaded {len(data)} rows and {len(data.columns)} columns.")
    print(data.head())
