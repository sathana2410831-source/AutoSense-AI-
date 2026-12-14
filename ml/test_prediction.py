
import pandas as pd
import joblib

model = joblib.load("models/best_model.pkl")

df = pd.read_csv("dataset/cleaned_engine_data.csv")

X = df.drop(columns=["Engine Condition"])

predictions = model.predict(X)

df["Predicted Class"] = predictions

print("\nPrediction Distribution:")
print(df["Predicted Class"].value_counts())

for label in [0, 1]:

    print(f"\nSample inputs for Class {label}:")

    samples = df[df["Predicted Class"] == label]

    print(samples.head(3).to_string(index=False))
