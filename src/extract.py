
import pandas as pd
from pathlib import Path

# Dataset location
FILE_PATH = Path("data/raw/online_retail_II.csv")

# Check file exists
if not FILE_PATH.exists():
    raise FileNotFoundError("Dataset file not found!")

# Read CSV
data = pd.read_csv(
    FILE_PATH,
    encoding="ISO-8859-1"
)

print("Dataset successfully loaded!")

print("\nTotal Rows:", len(data))

print("\nColumns:")
print(data.columns.tolist())

print("\nFirst 5 Records:")
print(data.head())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nData Types:")
print(data.dtypes)

print("\nDataset Shape:")
print(data.shape)
