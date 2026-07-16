"""
Functions for cleaning and preparing the avocado dataset for modeling.
"""

import pandas as pd

from src.config import DROP_COLUMNS, TARGET_COLUMN


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop unnecessary columns and handle missing values.

    Arguments:
        df: the raw avocado DataFrame.

    Returns:
        A cleaned DataFrame.
    """
    df = df.copy()

    # Drop columns that exist in the DataFrame (safe if some are already gone)
    cols_to_drop = [c for c in DROP_COLUMNS if c in df.columns]
    df = df.drop(columns=cols_to_drop)

    # There are no missing values in the original dataset, but this keeps
    # the pipeline safe if you swap in a different/updated version of it.
    df = df.dropna()

    return df


def encode_features(df: pd.DataFrame, method: str = "label") -> pd.DataFrame:
    """
    Encode categorical columns ('region', 'type') so they can be used by
    ML models, which only understand numbers.

    Arguments:
        df: a cleaned DataFrame containing 'region' and 'type' columns.
        method: 'label' for simple integer codes (fast, used in the
                Linear Regression notebook), or 'onehot' for one-hot /
                dummy encoding (used in the model comparison notebook).

    Returns:
        A DataFrame with categorical columns encoded numerically.
    """
    df = df.copy()

    if method == "label":
        for col in ["region", "type"]:
            if col in df.columns:
                df[col] = df[col].astype("category").cat.codes
        return df

    if method == "onehot":
        categorical_cols = [c for c in ["region", "type", "year"] if c in df.columns]
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
        return df

    raise ValueError("method must be 'label' or 'onehot'")


def split_features_target(df: pd.DataFrame):
    """
    Split a DataFrame into features (X) and target (y).
    """
    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]
    return X, y
