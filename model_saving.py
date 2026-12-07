import joblib
import pandas as pd

# Load saved model
model = joblib.load("best_churn_model.pkl")

print("Model Loaded Successfully!")

# 2. Import Test Data

from feature_engineering import X_test, y_test

# 3. Select One Customer

sample_customer = X_test.iloc[[0]]

# 4. Make Prediction

prediction = model.predict(sample_customer)[0]

# 5. Display Result

if prediction == 1:
    print("Customer may leave the company!")
else:
    print("Customer is likely to stay!")

# 6. Check Actual Result

actual = y_test.iloc[0]

print("Predicted Churn:", prediction)
print("Actual Churn:", actual)

if prediction == actual:
    print("Prediction is Correct!")
else:
    print("Prediction is Incorrect!")

# 7. Predict Multiple Customers

multiple_customers = X_test.iloc[:10]

predictions = model.predict(multiple_customers)

# 8. Compare Predicted and Actual Results

results = pd.DataFrame({
    "Predicted Churn": predictions,
    "Actual Churn": y_test.iloc[:10].values
})

print("\nMultiple Customer Predictions:")
print(results)

# 9. Check Correct Predictions

correct_predictions = (predictions == y_test.iloc[:10].values).sum()

print("\nCorrect Predictions:", correct_predictions, "out of 10")

# 10. Full Model Evaluation

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)

# Predict on complete test data
y_pred_full = model.predict(X_test)

# Calculate evaluation metrics
print("\nFULL MODEL EVALUATION")

print("Accuracy:",
      accuracy_score(y_test, y_pred_full))

print("Precision:",
      precision_score(y_test, y_pred_full))

print("Recall:",
      recall_score(y_test, y_pred_full))

print("F1 Score:",
      f1_score(y_test, y_pred_full))

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred_full))

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred_full))

# ROC-AUC Score
y_prob = model.predict_proba(X_test)[:, 1]

print("ROC-AUC Score:",
      roc_auc_score(y_test, y_prob))

# 11. Confusion Matrix Visualization

import matplotlib.pyplot as plt
import seaborn as sns

cm = confusion_matrix(y_test, y_pred_full)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["No Churn", "Churn"],
    yticklabels=["No Churn", "Churn"]
)

plt.xlabel("Predicted Values")
plt.ylabel("Actual Values")
plt.title("Customer Churn - Confusion Matrix")

plt.tight_layout()
plt.show()
# 12. Prediction Threshold Comparison

churn_prob = model.predict_proba(X_test)[:, 1]

thresholds = [0.40, 0.45, 0.50, 0.55, 0.60]

threshold_results = []

for threshold in thresholds:

    y_threshold = (churn_prob >= threshold).astype(int)

    threshold_results.append({
        "Threshold": threshold,
        "Precision": precision_score(y_test, y_threshold),
        "Recall": recall_score(y_test, y_threshold),
        "F1 Score": f1_score(y_test, y_threshold)
    })

threshold_df = pd.DataFrame(threshold_results)

print("\nTHRESHOLD COMPARISON")
print(threshold_df.to_string(index=False))

# 13. Select Best Threshold

best_threshold = 0.55

print("\nSelected Threshold:", best_threshold)

# Save selected threshold
joblib.dump(best_threshold, "best_threshold.pkl")

print("Threshold Saved Successfully!")
