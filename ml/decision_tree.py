
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from ml.data_split import load_and_split_data

import matplotlib.pyplot as plt
import seaborn as sns
import os
import joblib

# Step 1: Load training and testing data
X_train, X_test, y_train, y_test = load_and_split_data()

# Step 2: Create Decision Tree model
model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=5,
    random_state=42
)

# Step 3: Train the model
model.fit(X_train, y_train)

# Step 4: Make predictions
y_pred = model.predict(X_test)

# Step 5: Calculate accuracy
train_accuracy = model.score(X_train, y_train)
test_accuracy = accuracy_score(y_test, y_pred)

print("Training Accuracy:", train_accuracy * 100, "%")
print("Testing Accuracy:", test_accuracy * 100, "%")

# Step 6: Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Step 7: Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

print("\nConfusion Matrix:")
print(cm)

# Step 8: Create required folders
os.makedirs("static/graphs", exist_ok=True)
os.makedirs("models", exist_ok=True)

# Step 9: Visualize confusion matrix
plt.figure(figsize=(6, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=[0, 1],
    yticklabels=[0, 1]
)

plt.title("Decision Tree Confusion Matrix")
plt.xlabel("Predicted Condition")
plt.ylabel("Actual Condition")
plt.tight_layout()

plt.savefig("static/graphs/decision_tree_cm.png")
plt.close()

# Step 10: Visualize Decision Tree
plt.figure(figsize=(24, 12))

plot_tree(
    model,
    feature_names=X_train.columns.tolist(),
    class_names=["Class 0", "Class 1"],
    filled=True,
    rounded=True,
    fontsize=8
)

plt.tight_layout()
plt.savefig(
    "static/graphs/decision_tree.png",
    dpi=200
)
plt.close()

# Step 11: Save trained model
joblib.dump(model, "models/decision_tree.pkl")

print("\nDecision Tree model trained successfully!")
print("Model saved in models/decision_tree.pkl")
