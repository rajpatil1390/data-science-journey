# Student Mark Predictor

A machine learning web application that predicts a student's academic performance based on the number of hours studied. Built with **Python, scikit-learn, and Flask**, the project demonstrates a complete, end-to-end ML workflow — from data preprocessing and model training to deployment behind a clean, responsive web interface.

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.9%2B-blue">
  <img alt="Flask" src="https://img.shields.io/badge/Flask-Web%20Framework-black">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-ML%20Model-orange">
  <img alt="License" src="https://img.shields.io/badge/License-Educational-lightgrey">
</p>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Dataset](#dataset)
- [Machine Learning Workflow](#machine-learning-workflow)
- [Installation](#installation)
- [Usage](#usage)
- [Sample Prediction](#sample-prediction)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Learning Outcomes](#learning-outcomes)
- [Author](#author)
- [License](#license)

---

## Overview

The Student Mark Predictor estimates a student's expected marks from the number of hours they study, using a simple linear regression model trained on historical study-hour/marks data. The project covers the full ML lifecycle: data collection, preprocessing, model training, evaluation, serialization, and deployment as an interactive Flask web app.

## Features

- 🎯 Predicts student marks from study hours in real time
- 🖥️ Clean, responsive, and user-friendly web interface
- 🤖 Regression model built with scikit-learn
- 🔌 Flask backend for serving predictions
- 🗂️ Automatic logging of prediction history to CSV
- 📱 Mobile-friendly, modern UI design

## Tech Stack

| Category            | Technologies                |
| ------------------- | --------------------------- |
| Language            | Python                      |
| Machine Learning    | scikit-learn, NumPy, Pandas |
| Web Framework       | Flask                       |
| Frontend            | HTML5, CSS3                 |
| Model Serialization | Joblib                      |

## Project Structure

```
Student-Mark-Predictor/
│
├── app.py                          # Flask application entry point
├── requirements.txt                 # Project dependencies
├── student_mark_predictor.pkl       # Serialized trained model
├── students_mark_predictor.ipynb    # Model training notebook
├── smp_data_from_app.csv            # Logged prediction history
│
├── Dataset/
│   └── student_info.csv             # Source dataset
│
├── templates/
│   └── index.html                   # Web app frontend
│
├── static/
│   └── images/
│       └── raisoni.png              # Static assets
│
└── README.md
```

## Dataset

The dataset consists of two columns: hours studied and the corresponding marks obtained.

| Study Hours | Marks |
| ----------- | ----- |
| 2.5         | 21    |
| 5.1         | 47    |
| 8.0         | 80    |

Source file: `Dataset/student_info.csv`

## Machine Learning Workflow

1. **Data Import** — Load the raw dataset with Pandas
2. **Data Cleaning** — Handle missing values and inconsistencies
3. **Feature Selection** — Select study hours as the predictor variable
4. **Train-Test Split** — Partition the data for training and evaluation
5. **Model Training** — Fit a regression model to the training data
6. **Model Evaluation** — Assess performance using standard regression metrics
7. **Model Serialization** — Save the trained model with Joblib
8. **Deployment** — Serve predictions through a Flask web application

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/rajpatil1390/student-mark-predictor.git
cd student-mark-predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Start the application with either of the following commands:

```bash
python app.py
```

```bash
flask run
```

Then open your browser and navigate to:

```
http://127.0.0.1:5000
```

## Sample Prediction

**Input**

```
Study Hours = 7
```

**Output**

```
Predicted Marks = 78.5%
```

## Screenshots

Add a screenshot of the running application here:

```
static/images/project_screenshot.png
```

## Learning Outcomes

This project reinforced practical understanding of:

- End-to-end machine learning workflows
- Regression algorithms and model evaluation
- Flask framework fundamentals
- Frontend–backend integration
- Model deployment and serialization
- Data handling and manipulation with Pandas

## Author

**Raj Patil**
Data Science Student · Machine Learning Enthusiast · AI & Generative AI Learner

- GitHub: [@rajpatil1390](https://github.com/rajpatil1390)
- LinkedIn: *([www.linkedin.com/in/raj-patil-223172290](https://www.linkedin.com/in/raj-patil-223172290))*
