
import pandas as pd
from pathlib import Path

# ---------------------------------
# 1. FILE PATHS
# ---------------------------------

INPUT_FILE = Path(
    "data/processed/retail_r2_classified.csv"
)

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------
# 2. LOAD R2 DATA
# ---------------------------------

data = pd.read_csv(
    INPUT_FILE,
    encoding="ISO-8859-1"
)

rows_before = len(data)

print("R2 dataset loaded!")
print("Total rows:", rows_before)

# ---------------------------------
# 3. IDENTIFY MISSING CUSTOMER IDs
# ---------------------------------

missing_customer_mask = (
    data["Customer ID"].isna()
)

missing_customer_count = int(
    missing_customer_mask.sum()
)

print(
    "\nMissing Customer IDs:",
    missing_customer_count
)

# ---------------------------------
# 4. CREATE CLEAN CUSTOMER ID
# ---------------------------------

# Preserve original Customer ID.
# Create a separate standardized column.

customer_numeric = pd.to_numeric(
    data["Customer ID"],
    errors="coerce"
)

customer_id_clean = (
    customer_numeric
    .astype("Int64")
    .astype("string")
)

data["customer_id_clean"] = (
    customer_id_clean.fillna("CASH_CUSTOMER")
)

# ---------------------------------
# 5. PLACEHOLDER CUSTOMER FLAG
# ---------------------------------

data["is_placeholder_customer"] = (
    missing_customer_mask
)

# ---------------------------------
# 6. VERIFY CUSTOMER COUNTS
# ---------------------------------

actual_customers = (
    data.loc[
        ~data["is_placeholder_customer"],
        "customer_id_clean"
    ].nunique()
)

placeholder_rows = int(
    data["is_placeholder_customer"].sum()
)

print("\n========== R3 REPORT ==========")

print("Total rows:", len(data))

print("Cash sale rows:", placeholder_rows)

print("Distinct real customers:", actual_customers)

print(
    "Placeholder customer:",
    data["customer_id_clean"].eq("CASH_CUSTOMER").sum()
)

# ---------------------------------
# 7. VALIDATION
# ---------------------------------

assert len(data) == rows_before

assert data["customer_id_clean"].notna().all()

assert (
    data.loc[
        data["is_placeholder_customer"],
        "customer_id_clean"
    ].eq("CASH_CUSTOMER").all()
)

print("\nR3 validation successful!")

# ---------------------------------
# 8. SAVE OUTPUT
# ---------------------------------

OUTPUT_FILE = (
    OUTPUT_DIR / "retail_r3_customers.csv"
)

data.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nR3 completed successfully!")
print("Output saved:", OUTPUT_FILE)

# ---------------------------------
# 9. SAVE SUMMARY
# ---------------------------------

summary = pd.DataFrame({
    "metric": [
        "total_rows",
        "missing_customer_id_rows",
        "distinct_real_customers"
    ],
    "value": [
        len(data),
        missing_customer_count,
        actual_customers
    ]
})

summary.to_csv(
    OUTPUT_DIR / "r3_summary.csv",
    index=False
)
