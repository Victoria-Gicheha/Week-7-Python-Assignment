import pandas as pd

# Load the dataset (Excel in your case)
df = pd.read_csv("IRIS.csv")

# 1. Compute basic statistics
print("Basic statistics of numerical columns:\n")
print(df.describe(), "\n")

# 2. Group by categorical column 'species' and compute mean of each numerical column
print("Mean values of numerical features grouped by species:\n")
print(df.groupby("species").mean(), "\n")

# 3. Additional: Median grouped by species (for deeper insight)
print("Median values of numerical features grouped by species:\n")
print(df.groupby("species").median(), "\n")
