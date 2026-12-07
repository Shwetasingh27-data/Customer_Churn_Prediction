# Customer Churn Prediction System

## 1. Project Overview

The Customer Churn Prediction System is a Machine Learning project that predicts whether a telecom customer is likely to leave the company.

This project uses customer information and service details to identify customers who are at risk of leaving. It helps businesses understand customer behaviour and improve customer retention strategies.

## 2. Problem Statement

Customer churn is a major challenge for telecommunication companies.

Losing customers can affect business revenue and growth. This project uses Machine Learning techniques to predict customer churn and classify customers into high-risk and low-risk categories.

## 3. Project Objectives

- Predict whether a customer is likely to leave the company.
- Identify customers at high risk of churn.
- Analyze customer behaviour and service usage.
- Calculate customer churn probability.
- Support customer retention strategies.
- Provide an interactive web application for predictions.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- VS Code

## 5. Dataset

- Dataset Name: Telco Customer Churn Dataset
- Dataset Type: Customer information and service details
- Target Column: Churn
- Customer Identifier: customerID
- Processed Dataset: `data/processed/cleaned_customer_churn.csv`

The dataset contains customer demographic details, account information, subscribed services, and churn status.

## 6. Project Workflow

1. Data Collection
2. Data Cleaning
3. Data Inspection
4. Exploratory Data Analysis (EDA)
5. Feature Engineering
6. Data Preprocessing
7. Train-Test Split
8. Model Training
9. Model Evaluation
10. Threshold Optimization
11. Model Saving
12. Streamlit Web Application
13. Customer Churn Prediction
14. Prediction History and CSV Download

## 7. Data Preprocessing

The following preprocessing techniques were used:

- Removed unnecessary customer identifiers.
- Separated independent and dependent variables.
- Converted the target variable into numerical values.
- Applied One-Hot Encoding to categorical features.
- Split the dataset into training and testing sets.
- Used stratified sampling to maintain the target distribution.

## 8. Model Evaluation

The trained Machine Learning model was evaluated using the following metrics:

- Accuracy: Approximately 74%
- ROC-AUC Score: 0.8412
- Selected Prediction Threshold: 0.55

### Confusion Matrix

- True Negatives: 749
- False Positives: 286
- False Negatives: 82
- True Positives: 292

### Threshold Optimization

Different prediction thresholds were tested to balance Precision and Recall.

A threshold of 0.55 was selected because it achieved the highest F1-score among the tested thresholds.

## 9. Streamlit Web Application

An interactive web application was developed using Streamlit.

### Application Features

- Customer detail input form.
- Customer churn probability prediction.
- High-risk and low-risk classification.
- Prediction threshold display.
- Customer prediction history.
- Total prediction count.
- Download prediction history as a CSV file.

## 10. Project Structure

```text
Customer_Churn_Prediction/
│
├── data/
│   ├── raw/
│   └── processed/
│       └── cleaned_customer_churn.csv
│
├── app.py
├── dashboard.py
├── data_cleaning.py
├── data_inspection.py
├── eda_analysis.py
├── feature_engineering.py
├── model_training.py
├── model_saving.py
│
├── best_churn_model.pkl
├── best_threshold.pkl
│
└── README.md
```

## 11. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Customer_Churn_Prediction
```

### Step 3: Activate Virtual Environment

Windows PowerShell:

```bash
.venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 12. Live Project Links

### 1. Customer Churn Prediction App
[Open Customer Churn Prediction App](https://customerchurnprediction-o7z583ow7nbcsahqd2px5k.streamlit.app/)

### 2. Customer Churn Analysis Dashboard
[Open Customer Churn Analysis Dashboard](https://customerchurnprediction-m5tnd6zitzfyrpfdnqw5c7.streamlit.app/)
