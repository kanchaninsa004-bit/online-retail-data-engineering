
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

rows_before = len(data)

print("Rows Before R1:", rows_before)


# ---------------------------------
# 3. IDENTIFY EXACT DUPLICATES
# ---------------------------------

duplicate_mask = data.duplicated(
    keep="first"
)

duplicate_rows = data.loc[
    duplicate_mask
].copy()

duplicates_removed = len(duplicate_rows)


# ---------------------------------
# 4. SAVE DUPLICATE AUDIT
# ---------------------------------

duplicate_rows.insert(
    0,
    "source_row_number",
    duplicate_rows.index + 2
)

duplicate_rows.to_csv(
    OUTPUT_DIR / "r1_duplicate_rows.csv",
    index=False
)


# ---------------------------------
# 5. REMOVE EXACT DUPLICATES
# ---------------------------------

cleaned_data = data.drop_duplicates(
    keep="first"
).copy()

rows_after = len(cleaned_data)


# ---------------------------------
# 6. VERIFY RESULTS
# ---------------------------------

print("\nR1 DUPLICATE REMOVAL REPORT")

print("Rows Before:", rows_before)

print("Duplicates Removed:", duplicates_removed)

print("Rows After:", rows_after)

print(
    "Remaining Duplicates:",
    cleaned_data.duplicated().sum()
)

assert rows_before - duplicates_removed == rows_after

assert cleaned_data.duplicated().sum() == 0


# ---------------------------------
# 7. SAVE CLEANED DATA
# ---------------------------------

cleaned_data.to_csv(
    OUTPUT_DIR / "retail_r1_deduplicated.csv",
    index=False
)

print("\nR1 completed successfully!")

print("Cleaned dataset saved.")

print("Duplicate audit saved.")
