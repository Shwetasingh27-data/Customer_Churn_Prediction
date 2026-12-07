import pandas as pd

# 1. Load original dataset
df = pd.read_csv("data/raw/Telco-Customer-Churn.csv")

print("Original Shape:", df.shape)

# 2. Check duplicate records
print("Duplicate Records:", df.duplicated().sum())

# 3. Convert blank spaces into missing values
df["TotalCharges"] = df["TotalCharges"].str.strip()

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Handle missing values
df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

# 6. Verify data type
print("\nTotalCharges Data Type:")
print(df["TotalCharges"].dtype)

# 7. Verify missing values
print("\nRemaining Missing Values:")
print(df.isnull().sum().sum())

# 8. Save cleaned dataset
df.to_csv(
    "data/processed/cleaned_customer_churn.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
print("Final Shape:", df.shape)
