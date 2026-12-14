
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from ml.data_split import load_and_split_data

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

# Step 1: Load training and testing data
X_train, X_test, y_train, y_test = load_and_split_data()

# Step 2: Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Step 3: Train the model
model.fit(X_train, y_train)

# Step 4: Predict engine conditions
y_pred = model.predict(X_test)

# Step 5: Calculate accuracy
train_accuracy = model.score(X_train, y_train)
test_accuracy = accuracy_score(y_test, y_pred)

print("Training Accuracy:", train_accuracy * 100, "%")
print("Testing Accuracy:", test_accuracy * 100, "%")

# Step 6: Classification report
print("\nClassification Report:")
print(classification_report(
    y_test, y_pred, zero_division=0
))

# Step 7: Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

print("\nConfusion Matrix:")
print(cm)

# Step 8: Create required folders
os.makedirs("models", exist_ok=True)
os.makedirs("static/graphs", exist_ok=True)

# Step 9: Plot confusion matrix
plt.figure(figsize=(6, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=[0, 1],
    yticklabels=[0, 1]
)

plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted Condition")
plt.ylabel("Actual Condition")
plt.tight_layout()

plt.savefig("static/graphs/random_forest_cm.png")
plt.close()

# Step 10: Calculate feature importance
importance = pd.Series(
    model.feature_importances_,
    index=X_train.columns
).sort_values(ascending=False)

print("\nFeature Importance:")
print(importance)

# Step 11: Plot feature importance
plt.figure(figsize=(10, 6))

sns.barplot(
    x=importance.values,
    y=importance.index,
    color="steelblue"
)

plt.title("Engine Sensor Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Engine Parameters")
plt.tight_layout()

plt.savefig("static/graphs/feature_importance.png")
plt.close()

# Step 12: Save trained model
joblib.dump(model, "models/random_forest.pkl")

print("\nRandom Forest trained successfully!")
print("Model saved in models/random_forest.pkl")
