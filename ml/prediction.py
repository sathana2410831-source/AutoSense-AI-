import joblib
import pandas as pd

# Step 1: Load the trained model
model = joblib.load("models/best_model.pkl")

# Step 2: Get sensor readings from user
rpm = float(input("Enter Engine RPM: "))
oil_pressure = float(input("Enter Lub oil pressure: "))
fuel_pressure = float(input("Enter Fuel pressure: "))
coolant_pressure = float(input("Enter Coolant pressure: "))
oil_temp = float(input("Enter Lub oil temperature: "))
coolant_temp = float(input("Enter Coolant temperature: "))

# Step 3: Convert inputs into a DataFrame
data = pd.DataFrame([[
    rpm,
    oil_pressure,
    fuel_pressure,
    coolant_pressure,
    oil_temp,
    coolant_temp
]], columns=[
    "Engine rpm",
    "Lub oil pressure",
    "Fuel pressure",
    "Coolant pressure",
    "lub oil temp",
    "Coolant temp"
])

# Step 4: Predict engine condition
prediction = model.predict(data)

# Step 5: Get prediction probabilities
probabilities = model.predict_proba(data)

# Step 6: Display result
print("\nPredicted Engine Condition:", prediction[0])

for label, probability in zip(
    model.classes_, probabilities[0]
):
    print(f"Class {label}: {probability * 100:.2f}%")