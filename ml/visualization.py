
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Step 1: Load cleaned dataset
df = pd.read_csv("dataset/cleaned_engine_data.csv")

# Step 2: Create graph storage folder
os.makedirs("static/graphs", exist_ok=True)

# Step 3: Set graph appearance
sns.set_theme(style="whitegrid")

# Step 4: Engine condition distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Engine Condition"
)

plt.title("Engine Condition Distribution")
plt.xlabel("Engine Condition")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig("static/graphs/condition_distribution.png")
plt.close()

# Step 5: Histograms of sensor parameters
features = df.drop(columns=["Engine Condition"])

features.hist(
    figsize=(12, 8),
    bins=30,
    color="steelblue",
    edgecolor="black"
)

plt.suptitle("Engine Sensor Data Distribution")
plt.tight_layout()

plt.savefig("static/graphs/sensor_distribution.png")
plt.close()

# Step 6: Correlation heatmap
plt.figure(figsize=(10, 7))

correlation = df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    center=0
)

plt.title("Engine Parameter Correlation")
plt.tight_layout()

plt.savefig("static/graphs/correlation_heatmap.png")
plt.close()

# Step 7: Coolant temperature box plot
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Engine Condition",
    y="Coolant temp"
)

plt.title("Coolant Temperature vs Engine Condition")
plt.tight_layout()

plt.savefig("static/graphs/temperature_boxplot.png")
plt.close()

# Step 8: Scatter plot
plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Engine rpm",
    y="Lub oil pressure",
    hue="Engine Condition",
    alpha=0.4,
    palette="Set1"
)

plt.title("Engine RPM vs Lub Oil Pressure")
plt.tight_layout()

plt.savefig("static/graphs/rpm_pressure_scatter.png")
plt.close()

print("Data visualization completed successfully!")
print("All graphs saved inside static/graphs")
