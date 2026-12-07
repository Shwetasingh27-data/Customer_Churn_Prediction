
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_customer_churn.csv")

sns.set_theme(style="darkgrid")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# 2. Churn distribution
print("\nChurn Distribution:")
print(df["Churn"].value_counts())

print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True) * 100)

# 3. Contract-wise churn rate
contract_churn = (
    pd.crosstab(df["Contract"], df["Churn"], normalize="index")["Yes"] * 100
)

print("\nContract-wise Churn Rate:")
print(contract_churn)

# Chart 1: Customer Churn Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()

# Chart 2: Contract-wise Churn Rate
plt.figure(figsize=(8, 5))
contract_churn.plot(kind="bar")
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Chart 3: Monthly Charges vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Churn Status")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.show()

# Chart 4: Tenure vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="tenure")
plt.title("Customer Tenure vs Churn")
plt.xlabel("Churn Status")
plt.ylabel("Tenure (Months)")
plt.tight_layout()
plt.show()

print("\nEDA Analysis Completed Successfully!")
