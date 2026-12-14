
import pandas as pd
import numpy as np

# Step 1: Load original dataset
df = pd.read_csv("dataset/engine_data.csv")

print("Original dataset shape:", df.shape)

# Step 2: Remove extra spaces in column names
df.columns = df.columns.str.strip()

# Step 3: Convert columns into numerical values
df = df.apply(pd.to_numeric, errors="coerce")

# Step 4: Replace infinite values with missing values
df = df.replace([np.inf, -np.inf], np.nan)

# Step 5: Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Step 6: Remove rows with missing values
df = df.dropna()

# Step 7: Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Step 8: Remove identical duplicate rows
df = df.drop_duplicates()

# Step 9: Keep valid engine condition labels
df = df[df["Engine Condition"].isin([0, 1])]

# Step 10: Reset row index
df = df.reset_index(drop=True)

# Step 11: Display cleaned dataset information
print("\nCleaned dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nEngine condition distribution:")
print(df["Engine Condition"].value_counts())

# Step 12: Save cleaned dataset
df.to_csv("dataset/cleaned_engine_data.csv", index=False)

print("\nData preprocessing completed successfully!")
