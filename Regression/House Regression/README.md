# 🏠 House Price Prediction (Regression) — Beginner's Guide

A Flask web app that predicts house prices from the **USA Housing** dataset
using 13 different regression models, and lets you compare how accurate
each model is.

This README explains the project from scratch — no prior ML experience needed.

---

## 1. How the project is organized

```
House Regression/
├── USA_Housing.csv               # The raw dataset
├── model.py                      # Trains all 13 models & saves them
├── app.py                        # The Flask web app (loads models & predicts)
├── model_evaluation_results.csv  # Accuracy scores for every model
├── models/                       # Saved (trained) models, one .pkl per model
├── templates/                    # HTML pages the web app shows
│   ├── index.html                # Input form / home page
│   ├── results.html              # Shows one prediction
│   └── model.html                # Shows the model comparison table
├── requirements.txt              # Python packages needed to run everything
└── README.md                     # You are here
```

**The big picture:** `model.py` is run *once* to teach ("train") the models
and save them to disk. `app.py` then just *loads* those saved models and
uses them to answer prediction requests from the web page — it never
retrains anything itself.

---

## 2. The dataset

`USA_Housing.csv` has one row per (fictional) house, with these columns:

| Column                          | What it means                                   |
|----------------------------------|--------------------------------------------------|
| Avg. Area Income                 | Average income of people in that area            |
| Avg. Area House Age              | Average age of houses in that area (years)       |
| Avg. Area Number of Rooms        | Average number of rooms per house in that area   |
| Avg. Area Number of Bedrooms     | Average number of bedrooms per house in that area|
| Area Population                  | Population of the area                           |
| Price                            | The house price — **this is what we predict**    |
| Address                          | Text address (not used — not a numeric feature)  |

## 3. What is "regression"?

Regression is a type of Machine Learning where the goal is to predict a
**number** (like a price), as opposed to a category (like "cat" vs "dog",
which would be *classification*). We give the model examples of houses
with known prices, and it learns a mathematical relationship between the
house features and the price so it can guess the price of a *new* house.

## 4. Why 13 different models?

There isn't one "best" algorithm for every dataset, so this project trains
several very different approaches and compares them side-by-side:

- **Linear / Ridge / Lasso / Elastic Net / Robust / SGD / Polynomial
  Regression** — all variations of fitting a straight line (or curve)
  through the data. They differ mainly in how they penalize overly complex
  models or handle outliers.
- **KNN (K-Nearest Neighbors)** — predicts a price by looking at the most
  similar houses already seen.
- **SVM (Support Vector Machine)** — finds a boundary/curve that fits the
  data within a margin of tolerance.
- **Random Forest, XGBoost, LGBM** — "ensemble" tree-based models that
  combine many small decision trees; usually strong on tabular data.
- **ANN (Artificial Neural Network)** — a small neural network that learns
  non-linear patterns.

## 5. Why feature scaling matters (important beginner concept!)

Look at the raw feature ranges:

- `Avg. Area House Age` ≈ 3 to 10
- `Area Population` ≈ 20,000 to 60,000

Some models (SGD, ANN, SVM, KNN) calculate distances or gradients directly
from these numbers. Without adjusting for scale, a huge-range feature like
population can completely dominate a small-range one like house age — even
if age matters just as much for the price.

**The fix used in this project:** every model is wrapped in a
[scikit-learn `Pipeline`](https://scikit-learn.org/stable/modules/compose.html)
that first applies a `StandardScaler` (which rescales every feature to have
mean 0 and standard deviation 1) before handing the data to the actual
regression algorithm. For ANN and SVM, the target (price) is scaled too,
using `TransformedTargetRegressor`. Because scaling is baked into the saved
pipeline, `app.py` never has to remember to scale incoming form data itself
— it happens automatically inside `model.predict(...)`.

## 6. How model accuracy is measured

After training, each model predicts prices for houses it has **never seen**
(the 20% "test" split), and we compare those predictions to the real prices
using three metrics (see `model_evaluation_results.csv`):

- **MAE (Mean Absolute Error)** — average dollar amount the prediction was
  off by. Easiest to interpret: "on average, we were off by $X".
- **MSE (Mean Squared Error)** — like MAE, but squares each error first, so
  big mistakes are punished more heavily than small ones.
- **R² Score** — the percentage of price variation the model explains.
  `1.0` = perfect predictions, `0.0` = no better than always guessing the
  average price, negative = worse than that.

## 7. Running the project yourself

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Retrain all models from scratch
python model.py

# 3. Start the web app
python app.py

# 4. Open your browser to:
http://127.0.0.1:5000
```

On the home page, fill in the five house features, pick a model from the
dropdown, and click **Predict Price**. Click **View Model Evaluation
Results** anytime to see how every model compares.

## 8. Ideas for going further

- Try adding new features (e.g. number of bathrooms, location data).
- Tune each model's hyperparameters with `GridSearchCV` or `RandomizedSearchCV`.
- Add cross-validation instead of a single train/test split for more
  reliable accuracy estimates.
- Add input validation on the web form itself (e.g. min/max ranges).
