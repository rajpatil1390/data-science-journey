# ============================
# 1. Import Required Libraries
# ============================

import pandas as pd
import pickle
import os

# Split dataset into training and testing data
from sklearn.model_selection import train_test_split

# Import Regression Models
from sklearn.linear_model import (
    LinearRegression,
    Ridge,
    Lasso,
    ElasticNet,
    SGDRegressor,
    HuberRegressor
)

from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor

# Polynomial Regression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline

# Boosting Models
import xgboost as xgb
import lightgbm as lgb

# Evaluation Metrics
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ============================
# 2. Create Models Folder
# ============================

# Create "models" folder if it does not exist
os.makedirs("models", exist_ok=True)


# ============================
# 3. Load Dataset
# ============================

# Read the USA Housing dataset
data = pd.read_csv("USA_Housing.csv")


# ============================
# 4. Separate Features & Target
# ============================

# Input features (X)
X = data.drop(["Price", "Address"], axis=1)

# Target variable (y)
y = data["Price"]


# ============================
# 5. Split Dataset
# ============================

# 80% Training Data
# 20% Testing Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=0
)


# ============================
# 6. Define Machine Learning Models
# ============================

models = {

    "Linear Regression": LinearRegression(),

    "Robust Regression": HuberRegressor(),

    "Ridge Regression": Ridge(),

    "Lasso Regression": Lasso(),

    "Elastic Net Regression": ElasticNet(),

    "Polynomial Regression": Pipeline([
        ("poly", PolynomialFeatures(degree=4)),
        ("linear", LinearRegression())
    ]),

    "SGD Regression": SGDRegressor(),

    "ANN": MLPRegressor(
        hidden_layer_sizes=(100,),
        max_iter=1000
    ),

    "Random Forest": RandomForestRegressor(),

    "SVM": SVR(),

    "KNN": KNeighborsRegressor(),

    "XGBoost": xgb.XGBRegressor(),

    "LGBM": lgb.LGBMRegressor()
}


# ============================
# 7. Train and Evaluate Models
# ============================

# Empty list to store evaluation results
results = []

# Loop through every model
for name, model in models.items():

    # Train the model
    model.fit(X_train, y_train)

    # Predict on test data
    y_pred = model.predict(X_test)

    # Calculate evaluation metrics
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    # Store results
    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "R2 Score": r2
    })

    # Save trained model as Pickle file
    with open(f"models/{name}.pkl", "wb") as file:
        pickle.dump(model, file)


# ============================
# 8. Save Evaluation Results
# ============================

# Convert results into DataFrame
results_df = pd.DataFrame(results)

# Save as CSV file
results_df.to_csv(
    "model_evaluation_results.csv",
    index=False
)


