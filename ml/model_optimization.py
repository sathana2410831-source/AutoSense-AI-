
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import StratifiedKFold

from sklearn.metrics import accuracy_score
from sklearn.metrics import balanced_accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from ml.data_split import load_and_split_data

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import joblib
import os

# Step 1: Load the dataset
X_train, X_test, y_train, y_test = load_and_split_data()

# Step 2: Define cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Step 3: Define Decision Tree parameters
dt_params = {
    "max_depth": [5, 10, 15],
    "min_samples_split": [2, 10],
    "class_weight": [None, "balanced"]
}

# Step 4: Define Random Forest parameters
rf_params = {
    "n_estimators": [50, 100],
    "max_depth": [5, 10, 15],
    "class_weight": [None, "balanced"]
}

# Step 5: Decision Tree Grid Search
dt_search = GridSearchCV(
    DecisionTreeClassifier(random_state=42),
    dt_params,
    cv=cv,
    scoring="balanced_accuracy",
    n_jobs=-1,
    verbose=1
)

print("Optimizing Decision Tree...")
dt_search.fit(X_train, y_train)

# Step 6: Random Forest Grid Search
rf_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    rf_params,
    cv=cv,
    scoring="balanced_accuracy",
    n_jobs=-1,
    verbose=1
)

print("\nOptimizing Random Forest...")
rf_search.fit(X_train, y_train)

# Step 7: Display best parameters
print("\nBest Decision Tree Parameters:")
print(dt_search.best_params_)

print("\nBest Random Forest Parameters:")
print(rf_search.best_params_)

# Step 8: Compare validation scores
dt_score = dt_search.best_score_
rf_score = rf_search.best_score_

print("\nDecision Tree CV Score:", dt_score)
print("Random Forest CV Score:", rf_score)

# Step 9: Select best model
if rf_score > dt_score:
    best_model = rf_search.best_estimator_
    best_name = "Random Forest"
else:
    best_model = dt_search.best_estimator_
    best_name = "Decision Tree"

print("\nSelected Model:", best_name)

# Step 10: Evaluate selected model
y_pred = best_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
balanced_acc = balanced_accuracy_score(y_test, y_pred)

print("\nTesting Accuracy:", accuracy * 100, "%")
print("Balanced Accuracy:", balanced_acc * 100, "%")

print("\nClassification Report:")
print(classification_report(
    y_test, y_pred, zero_division=0
))

# Step 11: Create folders
os.makedirs("models", exist_ok=True)
os.makedirs("static/graphs", exist_ok=True)

# Step 12: Plot model comparison
results = pd.DataFrame({
    "Model": ["Decision Tree", "Random Forest"],
    "CV Score": [dt_score * 100, rf_score * 100]
})

plt.figure(figsize=(7, 5))

sns.barplot(
    data=results,
    x="Model",
    y="CV Score"
)

plt.title("Model Comparison")
plt.ylabel("CV Balanced Accuracy (%)")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("static/graphs/model_comparison.png")
plt.close()

# Step 13: Plot best model confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

plt.figure(figsize=(6, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=[0, 1],
    yticklabels=[0, 1]
)

plt.title("Optimized Model Confusion Matrix")
plt.xlabel("Predicted Condition")
plt.ylabel("Actual Condition")
plt.tight_layout()

plt.savefig("static/graphs/best_model_cm.png")
plt.close()

# Step 14: Save selected model
joblib.dump(best_model, "models/best_model.pkl")

print("\nModel optimization completed!")
print("Best model saved in models/best_model.pkl")

