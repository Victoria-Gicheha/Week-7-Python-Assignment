import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure seaborn style
sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv("IRIS.csv")

# --- 1. Line Chart (fake time trend using index for demo) ---
plt.figure(figsize=(8,5))
sns.lineplot(x=df.index, y="sepal_length", data=df, color="blue")
plt.title("Line Chart: Sepal Length Across Samples")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.show()

# --- 2. Bar Chart: Average petal length per species ---
plt.figure(figsize=(7,5))
sns.barplot(x="species", y="petal_length", data=df, palette="viridis", ci=None)
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# --- 3. Histogram: Distribution of sepal width ---
plt.figure(figsize=(7,5))
sns.histplot(df["sepal_width"], bins=15, kde=True, color="purple")
plt.title("Histogram of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# --- 4. Scatter Plot: Sepal length vs. Petal length ---
plt.figure(figsize=(7,5))
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df, palette="deep")
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()
