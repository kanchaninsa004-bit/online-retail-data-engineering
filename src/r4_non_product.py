
import pandas as pd
from pathlib import Path

# File paths
RAW_FILE = Path("data/raw/online_retail_II.csv")
REFERENCE_FILE = Path("data/reference/non_product_codes.csv")

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
print("Loading retail dataset...")

df = pd.read_csv(
    RAW_FILE,
    encoding="ISO-8859-1",
    dtype={"StockCode": "string"}
)

# Load reference codes
reference = pd.read_csv(
    REFERENCE_FILE,
    dtype={"stock_code": "string"}
)

# Validate required columns
if "StockCode" not in df.columns:
    raise ValueError("StockCode column missing!")

if "stock_code" not in reference.columns:
    raise ValueError("stock_code column missing!")

# Normalize stock codes
df["StockCode"] = df["StockCode"].str.strip().str.upper()

reference["stock_code"] = (
    reference["stock_code"].str.strip().str.upper()
)

# Identify non-product codes
non_product_codes = set(reference["stock_code"].dropna())

df["record_type"] = df["StockCode"].map(
    lambda x: "non_product"
    if pd.notna(x) and x in non_product_codes
    else "product"
)

# Separate records
products = df[df["record_type"] == "product"].copy()

excluded = df[df["record_type"] == "non_product"].copy()

# Save outputs
df.to_csv(
    OUTPUT_DIR / "retail_r4_classified.csv",
    index=False
)

products.to_csv(
    OUTPUT_DIR / "retail_r4_products.csv",
    index=False
)

excluded.to_csv(
    OUTPUT_DIR / "retail_r4_excluded.csv",
    index=False
)

# Summary
print("\n===== R4 CLASSIFICATION REPORT =====")

print("Total rows:", len(df))
print("Product rows:", len(products))
print("Non-product rows:", len(excluded))
print("Reference codes:", len(non_product_codes))

print("\nExcluded stock codes:")
print(excluded["StockCode"].value_counts())

print("\nR4 classification completed successfully!")
