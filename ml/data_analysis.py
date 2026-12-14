
import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/engine_data.csv")

# Display first five rows
print("First 5 records:")
print(df.head())

# Display number of rows and columns
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Display data types
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Count engine conditions
print("\nEngine condition count:")
print(df["Engine Condition"].value_counts())

# Statistical information
print("\nStatistical information:")
print(df.describe())
