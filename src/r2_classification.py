
import pandas as pd
from pathlib import Path

# ----------------------------------
# 1. FILE PATHS
# ----------------------------------

INPUT_FILE = Path(
    "data/processed/retail_r1_deduplicated.csv"
)

OUTPUT_DIR = Path("data/processed")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ----------------------------------
# 2. LOAD R1 CLEANED DATA
# ----------------------------------

data = pd.read_csv(
    INPUT_FILE,
    encoding="ISO-8859-1"
)

print("R1 Dataset Loaded Successfully")

print("Total Rows:", len(data))


# ----------------------------------
# 3. IDENTIFY CANCELLATIONS
# ----------------------------------

invoice_number = (
    data["Invoice"]
    .astype("string")
    .str.strip()
    .str.upper()
)

data["is_cancellation"] = (
    invoice_number.str.startswith("C", na=False)
)


# ----------------------------------
# 4. IDENTIFY NEGATIVE QUANTITY
# ----------------------------------

data["is_negative_quantity"] = (
    pd.to_numeric(
        data["Quantity"],
        errors="coerce"
    ) < 0
)


# ----------------------------------
# 5. CLASSIFY NEGATIVE QUANTITY
# ----------------------------------

data["is_stock_writeoff"] = (
    data["is_negative_quantity"]
    & ~data["is_cancellation"]
)


# ----------------------------------
# 6. COUNT SEPARATELY
# ----------------------------------

cancellation_count = int(
    data["is_cancellation"].sum()
)

negative_quantity_count = int(
    data["is_stock_writeoff"].sum()
)


# ----------------------------------
# 7. PRINT REPORT
# ----------------------------------

print("\n========== R2 REPORT ==========")

print(
    "Cancellation Lines:",
    cancellation_count
)

print(
    "Negative Quantity Lines (excluding cancellations):",
    negative_quantity_count
)

print(
    "Total Rows:",
    len(data)
)


# ----------------------------------
# 8. VALIDATION
# ----------------------------------

assert (
    not (
        data["is_cancellation"]
        & data["is_stock_writeoff"]
    ).any()
)

print("\nR2 Validation Successful!")


# ----------------------------------
# 9. SAVE CLASSIFIED DATA
# ----------------------------------

OUTPUT_FILE = (
    OUTPUT_DIR / "retail_r2_classified.csv"
)

data.to_csv(
    OUTPUT_FILE,
    index=False
)


# ----------------------------------
# 10. SAVE SUMMARY
# ----------------------------------

summary = pd.DataFrame({
    "issue_type": [
        "Cancellation",
        "Negative Quantity - Stock Write-off"
    ],
    "count": [
        cancellation_count,
        negative_quantity_count
    ]
})

summary.to_csv(
    OUTPUT_DIR / "r2_summary.csv",
    index=False
)

print("\nR2 completed successfully!")
print("Output:", OUTPUT_FILE)
