
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_customer_churn.csv")

# Display first 5 records
print("First 5 Records:")
print(df.head())

# Check dataset shape
print("\nDataset Shape:")
print(df.shape)

# Check column data types
print("\nColumn Data Types:")
print(df.dtypes)

# Identify categorical columns
categorical_columns = df.select_dtypes(
    include=["object"]
).columns.tolist()

print("\nCategorical Columns:")
print(categorical_columns)

# Identify numerical columns
numerical_columns = df.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

print("\nNumerical Columns:")
print(numerical_columns)


# Check unique values in categorical columns

for col in categorical_columns:
    print(f"\n{col}:")
    print(df[col].unique())


# Remove customerID because it is only an identifier

df = df.drop(columns=["customerID"])

# Separate features (X) and target (y)

X = df.drop(columns=["Churn"])
y = df["Churn"]

print("\nFeatures Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)

print("\nTarget Values:")
print(y.value_counts())


# 1. Convert target into numerical values
y = y.map({"Yes": 1, "No": 0})

# 2. Identify categorical columns
categorical_columns = X.select_dtypes(
    include=["object"]
).columns

# 3. Apply One-Hot Encoding
X_encoded = pd.get_dummies(
    X,
    columns=categorical_columns,
    drop_first=True,
    dtype=int
)

# 4. Check encoded data
print("\nEncoded Features Shape:")
print(X_encoded.shape)

print("\nFirst 5 Rows:")
print(X_encoded.head())

print("\nData Types:")
print(X_encoded.dtypes)


from sklearn.model_selection import train_test_split

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

print("\nTraining Target Distribution:")
print(y_train.value_counts())

print("\nTesting Target Distribution:")
print(y_test.value_counts())
print("\nEncoded Feature Names:")
print(X_encoded.columns.tolist())