# 🎓 Faculty Salary Prediction System

A machine learning web application that predicts faculty salary based on years of teaching experience, built with **Linear Regression** and deployed using **Streamlit**.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)

---

## 📌 Overview

This project trains a simple linear regression model on historical faculty salary data and serves it through an interactive web interface. Users enter years of teaching experience and receive a real-time estimated annual salary.

---

## 🚀 Features

- Interactive, responsive Streamlit web app
- Real-time salary prediction
- Slider and manual numeric input for experience
- Model status indicator and error handling
- Prediction timestamp for traceability

---

## 🛠 Tech Stack

| Category          | Tools         |
| ----------------- | ------------- |
| Language          | Python        |
| Data Handling     | Pandas, NumPy |
| Machine Learning  | Scikit-Learn  |
| Visualization     | Matplotlib    |
| Web App           | Streamlit     |
| Model Persistence | Pickle        |

---

## 📂 Project Structure

```
Regression/
│
├── app.py                       # Streamlit application
├── slr.py                       # Model training script
├── Salary_Data.csv              # Dataset
├── linear_regression_model.pkl  # Trained model
├── requirements.txt             # Python dependencies
└── README.md                    # Documentation
```

---

## 📊 Machine Learning Workflow

1. Load dataset
2. Preprocess data
3. Split into train/test sets
4. Train linear regression model
5. Evaluate model performance
6. Serialize model with Pickle
7. Deploy via Streamlit

---

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/yourusername/faculty-salary-prediction.git
cd faculty-salary-prediction
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

**Train the model**

```bash
python slr.py
```

This generates `linear_regression_model.pkl`.

**Run the web app**

```bash
streamlit run app.py
```

The app will be available at `http://localhost:8501`

---

## 📈 Model Details

| Attribute          | Value                         |
| ------------------ | ----------------------------- |
| Algorithm          | Linear Regression             |
| Input Feature      | Years of Experience           |
| Output             | Predicted Salary              |
| Evaluation Metrics | R² Score, Mean Squared Error |

---

## 👨‍💻 Developer

**Raj Patil**
Data Science Student · Machine Learning Enthusiast · AI & Generative AI Learner

---

<p align="center">Built with ❤️ using Python and Streamlit</p>
