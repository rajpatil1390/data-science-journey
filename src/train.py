"""
Train and compare several regression models on the avocado dataset.

Run this file directly to train all models and print a results table:

    python -m src.train
"""

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

from src.config import RANDOM_STATE, TEST_SIZE
from src.data_loader import load_data
from src.preprocessing import clean_data, encode_features, split_features_target

try:
    from xgboost import XGBRegressor
    HAS_XGBOOST = True
except ImportError:
    HAS_XGBOOST = False


def get_models() -> dict:
    """Return a dictionary of model name -> unfitted model instance."""
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_STATE),
        "Random Forest": RandomForestRegressor(random_state=RANDOM_STATE),
        "SVR": SVR(),
        "KNN": KNeighborsRegressor(),
    }
    if HAS_XGBOOST:
        models["XGBoost"] = XGBRegressor(random_state=RANDOM_STATE)
    return models


def train_and_evaluate(X_train, X_test, y_train, y_test) -> pd.DataFrame:
    """
    Train every model in get_models() and evaluate it on the test set.

    Returns:
        A DataFrame with MAE, MSE, and R2 score for each model,
        sorted by R2 score (best first).
    """
    results = {}

    for name, model in get_models().items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

        results[name] = {
            "MAE": round(mean_absolute_error(y_test, preds), 3),
            "MSE": round(mean_squared_error(y_test, preds), 3),
            "R2-score": round(r2_score(y_test, preds), 3),
        }

    results_df = pd.DataFrame(results).T
    results_df = results_df.sort_values("R2-score", ascending=False)
    return results_df


def main():
    df = load_data()
    df = clean_data(df)
    df = encode_features(df, method="onehot")

    X, y = split_features_target(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    print(f"Training set: {X_train.shape}, Test set: {X_test.shape}")
    if not HAS_XGBOOST:
        print("Note: xgboost is not installed, skipping the XGBoost model.")

    results = train_and_evaluate(X_train, X_test, y_train, y_test)
    print("\nModel comparison (sorted by R2 score, higher is better):\n")
    print(results)


if __name__ == "__main__":
    main()
