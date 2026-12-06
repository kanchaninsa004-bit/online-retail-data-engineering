
import pandas as pd
from pathlib import Path

# Input and output paths
INPUT_FILE = Path("data/processed/retail_r4_products.csv")
OUTPUT_FILE = Path("data/processed/retail_r5_clean.csv")

print("Loading R4 product dataset...")

df = pd.read_csv(
    INPUT_FILE,
    encoding="ISO-8859-1"
)

# Initial profiling
print("\n===== BEFORE CLEANING =====")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nMissing values:")
print(df.isnull().sum())

# Remove exact duplicate rows only
duplicate_count = df.duplicated().sum()

print("\nExact duplicate rows:", duplicate_count)

df = df.drop_duplicates().copy()

# Handle invalid records
before = len(df)

df = df[
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

invalid_count = before - len(df)

# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

# Final report
print("\n===== AFTER CLEANING =====")
print("Final rows:", len(df))
print("Duplicates removed:", duplicate_count)
print("Invalid rows removed:", invalid_count)
print("Missing values:")
print(df.isnull().sum())

print("\nSaved:", OUTPUT_FILE)
print("\nR5 CLEANING COMPLETED!")
