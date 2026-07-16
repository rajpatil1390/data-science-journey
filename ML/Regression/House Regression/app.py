# ==========================================
# Import Required Libraries
# ==========================================

from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle

# ==========================================
# Create Flask Application
# ==========================================

app = Flask(__name__)

# ==========================================
# List of Machine Learning Models
# (Must match the saved .pkl filenames)
# ==========================================

model_names = [
    "Linear Regression",
    "Robust Regression",
    "Ridge Regression",
    "Lasso Regression",
    "Elastic Net Regression",
    "Polynomial Regression",
    "SGD Regression",
    "ANN",
    "Random Forest",
    "SVM",
    "LGBM",
    "XGBoost",
    "KNN"
]

# ==========================================
# Load All Pickle Models
# ==========================================

models = {}

for name in model_names:
    with open(f"models/{name}.pkl", "rb") as file:
        models[name] = pickle.load(file)

# ==========================================
# Load Model Evaluation CSV
# ==========================================

results_df = pd.read_csv("model_evaluation_results.csv")

# ==========================================
# Home Page
# ==========================================

@app.route("/")
def index():
    return render_template(
        "index.html",
        model_names=model_names
    )

# ==========================================
# Prediction Page
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    model_name = request.form["model"]

    input_data = {
        "Avg. Area Income": float(request.form["Avg. Area Income"]),
        "Avg. Area House Age": float(request.form["Avg. Area House Age"]),
        "Avg. Area Number of Rooms": float(request.form["Avg. Area Number of Rooms"]),
        "Avg. Area Number of Bedrooms": float(request.form["Avg. Area Number of Bedrooms"]),
        "Area Population": float(request.form["Area Population"])
    }

    input_df = pd.DataFrame([input_data])

    if model_name in models:

        prediction = models[model_name].predict(input_df)[0]

        return render_template(
            "results.html",
            prediction=prediction,
            model_name=model_name
        )

    return jsonify({"error": "Model not found"}), 400

# ==========================================
# Model Evaluation Page
# ==========================================

@app.route("/results")
def results():

    return render_template(
        "model.html",
        tables=[results_df.to_html(classes="data", index=False)],
        titles=results_df.columns.values
    )

# ==========================================
# Run Flask Server
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)