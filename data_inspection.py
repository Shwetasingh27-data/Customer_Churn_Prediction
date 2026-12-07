
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/Telco-Customer-Churn.csv")

# 1. Dataset shape
print("Dataset Shape:")
print(df.shape)

# 2. Column names
print("\nColumn Names:")
print(df.columns.tolist())

# 3. Dataset information
print("\nDataset Information:")
df.info()

# 4. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 5. Missing values
print("\nMissing Values:")
print(df.isnull().sum())
# 6. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 7. Unique values in Churn
print("\nChurn Distribution:")
print(df["Churn"].value_counts())

# 8. TotalCharges data type
print("\nTotalCharges Data Type:")
print(df["TotalCharges"].dtype)

# 9. Empty spaces check
print("\nEmpty TotalCharges:")
print((df["TotalCharges"].str.strip() == "").sum())