import pandas as pd

df = pd.read_csv("dataset/cleaned_engine_data.csv")

print("\nOverall Sensor Statistics:")
print(df.describe().T)

print("\nClass-wise Average Values:")
print(df.groupby("Engine Condition").mean().T)

print("\nClass-wise Minimum Values:")
print(df.groupby("Engine Condition").min().T)

print("\nClass-wise Maximum Values:")
print(df.groupby("Engine Condition").max().T)

print("\nClass-wise Sensor Percentiles:")
print(df.groupby("Engine Condition").quantile([0.05, 0.95]).T)