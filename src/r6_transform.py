
import pandas as pd
from pathlib import Path

INPUT_FILE = Path("data/processed/retail_r4_products.csv")
OUTPUT_DIR = Path("data/processed")

print("Loading product dataset...")

df = pd.read_csv(
    INPUT_FILE,
    encoding="ISO-8859-1"
)

# Remove exact duplicates
df = df.drop_duplicates().copy()

# Separate returns from normal sales
returns = df[df["Quantity"] < 0].copy()

# Separate invalid price records
invalid = df[df["Price"] <= 0].copy()

# Keep valid positive sales
sales = df[
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

# Convert invoice date
sales["InvoiceDate"] = pd.to_datetime(
    sales["InvoiceDate"],
    errors="coerce"
)

returns["InvoiceDate"] = pd.to_datetime(
    returns["InvoiceDate"],
    errors="coerce"
)

# Calculate sales amount
sales["SalesAmount"] = (
    sales["Quantity"] * sales["Price"]
)

# Extract date features
sales["Year"] = sales["InvoiceDate"].dt.year
sales["Month"] = sales["InvoiceDate"].dt.month
sales["Day"] = sales["InvoiceDate"].dt.day

# Save outputs
sales.to_csv(
    OUTPUT_DIR / "retail_r6_sales.csv",
    index=False
)

returns.to_csv(
    OUTPUT_DIR / "retail_r6_returns.csv",
    index=False
)

invalid.to_csv(
    OUTPUT_DIR / "retail_r6_invalid.csv",
    index=False
)

print("\n===== R6 REPORT =====")
print("Valid sales:", len(sales))
print("Returns:", len(returns))
print("Invalid price records:", len(invalid))
print("Missing Customer IDs:", sales["Customer ID"].isna().sum())

print("\nR6 TRANSFORMATION COMPLETED!")
