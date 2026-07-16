

# 🥑 Avocado Price Prediction

A beginner-friendly machine learning project that predicts the **average price of avocados** in the US using historical retail sales data. This project covers the full data science workflow: exploring data, cleaning it, visualizing trends, and training/comparing several regression models.

This is a great project to learn from if you're new to data science, since it shows real, working code for every stage of an ML project.

![Avocados](images/Fruti.jpg)

---

## 📋 Table of Contents

1. [What this project does](#-what-this-project-does)
2. [Project structure](#-project-structure)
3. [Requirements](#-requirements)
4. [Setup (step-by-step)](#-setup-step-by-step)
5. [How to run it](#-how-to-run-it)
6. [Understanding the results](#-understanding-the-results)
7. [About the dataset](#-about-the-dataset)
8. [Notebooks explained](#-notebooks-explained)
9. [Troubleshooting](#-troubleshooting)
10. [Ideas to extend this project](#-ideas-to-extend-this-project)

---

## 🎯 What this project does

Given information about avocado sales (how many were sold, what type they were, which region, which year, etc.), the project trains machine learning models to **predict the average price** of an avocado.

It answers questions like:

- Which US region has the highest/lowest avocado prices?
- Does organic or conventional avocado cost more?
- How does the price change across different years?
- Which machine learning model predicts price the most accurately?

---

## 📁 Project structure

```
avocado-price-prediction/
│
├── data/
│   └── avocado.csv              # The raw dataset
│
├── notebooks/                   # Step-by-step, explorable Jupyter notebooks
│   ├── 01_pandas_and_eda.ipynb  # Pandas basics + exploring the data
│   ├── 02_price_regression.ipynb# Business questions + a first regression model
│   └── 03_model_comparison.ipynb# Comparing multiple ML models side-by-side
│
├── src/                         # Plain Python scripts (run from the command line)
│   ├── train.py                 # Trains models and saves the best one
│   └── predict.py               # Loads the saved model and makes a prediction
│
├── models/                      # Trained models get saved here (created automatically)
│
├── images/
│   └── Fruti.jpg
│
├── requirements.txt             # Python packages needed to run this project
├── .gitignore
└── README.md                    # You are here
```

---

## ✅ Requirements

- **Python 3.9 or newer** ([download here](https://www.python.org/downloads/) if you don't have it)
- **pip** (comes installed with Python)

You do **not** need to know machine learning to run this project — just follow the commands below.

---

## 🛠 Setup (step-by-step)

Open a terminal (Command Prompt / PowerShell on Windows, Terminal on Mac/Linux) and run these commands one at a time.

**1. Go into the project folder:**

```bash
cd avocado-price-prediction
```

**2. Create a virtual environment.** This keeps this project's packages separate from the rest of your computer (recommended, but you can skip this step if you prefer).

```bash
python -m venv venv
```

**3. Activate the virtual environment:**

- On **Windows**:
  ```bash
  venv\Scripts\activate
  ```
- On **Mac/Linux**:
  ```bash
  source venv/bin/activate
  ```

You'll know it worked because you'll see `(venv)` at the start of your terminal line.

**4. Install the required packages:**

```bash
pip install -r requirements.txt
```

That's it — setup is done! ✅

---

## ▶️ How to run it

You can either run the beginner-friendly Python scripts (recommended if you're just starting out) or explore the Jupyter notebooks (recommended if you want to learn step-by-step).

### Option A — Run the scripts (quickest)

**Train the models:**

```bash
python src/train.py
```

This will:

- load and clean the data
- train 4 different models (Linear Regression, Decision Tree, Random Forest, K-Nearest Neighbors)
- print a comparison table showing which model performed best
- save the best model to `models/best_model.joblib`

**Make a prediction with the saved model:**

```bash
python src/predict.py
```

This loads the model you just trained and prints a predicted avocado price for one example. Open `src/predict.py` in any text editor and change the numbers in `sample_input` to try your own values.

### Option B — Explore the notebooks (best for learning)

Start Jupyter:

```bash
jupyter notebook
```

This opens Jupyter in your browser. Open the notebooks in this order:

1. **`01_pandas_and_eda.ipynb`** — Learn core pandas commands and explore the raw dataset.
2. **`02_price_regression.ipynb`** — Answer business questions with charts and build a first regression model.
3. **`03_model_comparison.ipynb`** — Compare 6 different ML models (and, optionally, a small neural network) to see which predicts price best.

Run each cell from top to bottom using `Shift + Enter`.

> **Note:** notebook 3 optionally uses `xgboost` and `tensorflow` for two of its models. These are commented out in `requirements.txt` because they're larger installs — see [Troubleshooting](#-troubleshooting) if you want to run those cells too.

---

## 📊 Understanding the results

When you run `python src/train.py`, you'll see a table like this:

| Model               | MAE  | MSE  | R2 Score |
| ------------------- | ---- | ---- | -------- |
| Random Forest       | 0.11 | 0.02 | 0.85     |
| Decision Tree       | 0.14 | 0.05 | 0.69     |
| K-Nearest Neighbors | 0.17 | 0.06 | 0.63     |
| Linear Regression   | 0.24 | 0.10 | 0.39     |

What these mean:

- **MAE (Mean Absolute Error)** — on average, how far off the prediction was, in dollars. Lower is better.
- **MSE (Mean Squared Error)** — similar to MAE, but penalizes big mistakes more heavily. Lower is better.
- **R2 Score** — how much of the price variation the model explains, from 0 (no better than guessing the average) to 1 (perfect predictions). Higher is better.

In this project, **Random Forest** tends to perform the best, because avocado prices depend on non-linear relationships between features (like region and volume) that tree-based models capture well.

---

## 🥑 About the dataset

The dataset (`data/avocado.csv`) contains weekly retail scan data for Hass avocado sales in the US, originally sourced from the [Hass Avocado Board](https://hassavocadoboard.com/) and shared publicly on [Kaggle](https://www.kaggle.com/datasets/neuromusic/avocado-prices).

Key columns:

| Column                                                          | Meaning                                                     |
| --------------------------------------------------------------- | ----------------------------------------------------------- |
| `Date`                                                        | Week of the observation                                     |
| `AveragePrice`                                                | Average price of a single avocado (this is what we predict) |
| `Total Volume`                                                | Total number of avocados sold                               |
| `4046`, `4225`, `4770`                                    | Volume sold for specific avocado sizes (PLU codes)          |
| `Total Bags`, `Small Bags`, `Large Bags`, `XLarge Bags` | Volume sold by bag size                                     |
| `type`                                                        | `conventional` or `organic`                             |
| `year`                                                        | Year of the observation                                     |
| `region`                                                      | US region or city                                           |

---

## 📓 Notebooks explained

- **`01_pandas_and_eda.ipynb`** — A pandas reference/cheatsheet that also explores the avocado dataset. Good if you're new to pandas.
- **`02_price_regression.ipynb`** — Walks through answering real business questions (e.g. "which region has the cheapest avocados?") and builds a simple Linear Regression baseline.
- **`03_model_comparison.ipynb`** — Trains and compares 6 models (Linear Regression, Decision Tree, Random Forest, SVM, KNN, XGBoost) plus a small neural network, and ranks them by accuracy.

The scripts in `src/` are a simplified, cleaned-up version of the core logic in these notebooks, designed to run from the command line with a single command.

---

## 🐛 Troubleshooting

**"python: command not found"**
Try `python3` instead of `python` (common on Mac/Linux).

**"ModuleNotFoundError: No module named 'pandas'" (or similar)**
Make sure you activated your virtual environment (step 3 above) and ran `pip install -r requirements.txt`.

**I want to run the XGBoost / neural network cells in notebook 3**
Install the optional packages:

```bash
pip install xgboost tensorflow
```

**`jupyter: command not found`**
Make sure you installed `requirements.txt`, which includes the `notebook` package. Then re-run `jupyter notebook`.

**The Random Forest model is slow to train**
This is normal — it trains 200 trees. You can reduce `n_estimators` in `src/train.py` (in the `train_and_evaluate` function) to make it faster, at a small cost to accuracy.

---

## 💡 Ideas to extend this project

- Add more features, like the month of the year (already computed in notebook 3) or rolling averages.
- Try hyperparameter tuning with `GridSearchCV` to improve model accuracy.
- Build a simple web app (e.g. with Streamlit) so users can enter values and get a live price prediction.
- Try forecasting future prices using time-series methods instead of standard regression.

---

## 📜 License / Data Source

This project uses the [Avocado Prices dataset](https://www.kaggle.com/datasets/neuromusic/avocado-prices) from Kaggle, originally sourced from the Hass Avocado Board. Please refer to the Kaggle page for the dataset's license and terms of use.
