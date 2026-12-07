
# 1. Import required libraries

import pandas as pd

from feature_engineering import X_train, X_test, y_train, y_test

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)
# 2. Define Machine Learning Models

models = {

    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ]),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        random_state=42
    )
}

# 3. Train and Evaluate Models

results = []

for name, model in models.items():

    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
        # Model Evaluation

    print(f"\n{'='*50}")
    print(f"MODEL EVALUATION: {name}")
    print(f"{'='*50}")

    # 1. Confusion Matrix
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # 2. Classification Report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # 3. ROC-AUC Score
    y_prob = model.predict_proba(X_test)[:, 1]

    print("\nROC-AUC Score:")
    print(roc_auc_score(y_test, y_prob))

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred),
        "Recall": recall_score(y_test, y_pred),
        "F1 Score": f1_score(y_test, y_pred)
    })

# 4. Display Model Comparison

results_df = pd.DataFrame(results)

print("\n========== MODEL COMPARISON ==========")
print(results_df.to_string(index=False))

print("\nModel Training Completed Successfully!")
# 5. Select Best Model

best_model_name = "Logistic Regression"

best_model = models[best_model_name]

# 6. Save Best Model

import joblib

joblib.dump(best_model, "best_churn_model.pkl")

print("\nBest Model Selected:", best_model_name)

print("Model Saved Successfully!")