
import pandas as pd
from pathlib import Path

# ---------------------------------
# 1. FILE PATHS
# ---------------------------------

RAW_FILE = Path("data/raw/online_retail_II.csv")

OUTPUT_DIR = Path("data/processed")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------
# 2. LOAD ORIGINAL DATA
# ---------------------------------

data = pd.read_csv(
    RAW_FILE,
    encoding="ISO-8859-1"
)

print("=" * 50)
print("ONLINE RETAIL DATA PROFILING")
print("=" * 50)


# ---------------------------------
# 3. BASIC INFORMATION
# ---------------------------------

print("\n1. DATASET SHAPE")

print("Total Rows:", data.shape[0])
print("Total Columns:", data.shape[1])


# ---------------------------------
# 4. COLUMN INFORMATION
# ---------------------------------

print("\n2. COLUMN NAMES")

print(data.columns.tolist())


# ---------------------------------
# 5. DATA TYPES
# ---------------------------------

print("\n3. DATA TYPES")

print(data.dtypes)


# ---------------------------------
# 6. MISSING VALUES
# ---------------------------------

print("\n4. MISSING VALUES")

missing_values = data.isnull().sum()

print(missing_values)

print(
    "\nTotal Missing Cells:",
    data.isnull().sum().sum()
)


# ---------------------------------
# 7. EXACT DUPLICATE CHECK
# ---------------------------------

print("\n5. EXACT DUPLICATES")

duplicate_mask = data.duplicated(
    keep="first"
)

duplicate_count = int(duplicate_mask.sum())

print("Duplicate Rows:", duplicate_count)

print(
    "Rows Before Cleaning:",
    len(data)
)


# ---------------------------------
# 8. UNIQUE VALUES
# ---------------------------------

print("\n6. UNIQUE VALUES")

for column in data.columns:

    print(
        column,
        ":",
        data[column].nunique(dropna=False)
    )


# ---------------------------------
# 9. DATASET SUMMARY
# ---------------------------------

print("\n7. STATISTICAL SUMMARY")

print(data.describe(include="all").to_string())


# ---------------------------------
# 10. SAVE PROFILING REPORT
# ---------------------------------

profile_report = pd.DataFrame({
    "column": data.columns,
    "data_type": [
        str(data[column].dtype)
        for column in data.columns
    ],
    "missing_values": [
        int(data[column].isnull().sum())
        for column in data.columns
    ],
    "unique_values": [
        int(data[column].nunique(dropna=False))
        for column in data.columns
    ]
})

profile_report.to_csv(
    OUTPUT_DIR / "data_profile.csv",
    index=False
)

print("\nProfiling report saved successfully!")
