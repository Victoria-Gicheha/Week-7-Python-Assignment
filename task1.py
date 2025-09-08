# Step 1: Import pandas
import pandas as pd

# Step 2: Load the dataset 
df = pd.read_csv("IRIS.csv")

# Step 3: Display the first 5 rows
print("First few rows of the dataset:")
print(df.head())

# Step 4: Check structure (data types, non-null counts)
print("\nDataset info:")
print(df.info())

# Step 5: Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Step 6: Handle missing values
# Option A: Drop missing values
df_cleaned = df.dropna()