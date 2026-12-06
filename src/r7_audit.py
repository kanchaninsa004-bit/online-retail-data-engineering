
import pandas as pd
from pathlib import Path

BASE = Path("data/processed")

sales = pd.read_csv(BASE / "retail_r6_sales.csv")
returns = pd.read_csv(BASE / "retail_r6_returns.csv")
invalid = pd.read_csv(BASE / "retail_r6_invalid.csv")

print("===== R7 DATA QUALITY AUDIT =====")

print("\n1. RECORD COUNTS")
print("Sales:", len(sales))
print("Returns:", len(returns))
print("Invalid:", len(invalid))

print("\n2. DUPLICATE CHECK")
print("Sales duplicates:", sales.duplicated().sum())
print("Returns duplicates:", returns.duplicated().sum())
print("Invalid duplicates:", invalid.duplicated().sum())

print("\n3. SALES VALIDATION")
print("Non-positive quantities:",
      (sales["Quantity"] <= 0).sum())

print("Non-positive prices:",
      (sales["Price"] <= 0).sum())

print("\n4. DATE VALIDATION")
dates = pd.to_datetime(
    sales["InvoiceDate"],
    errors="coerce"
)

print("Invalid dates:", dates.isna().sum())

print("\n5. CUSTOMER VALIDATION")
print("Missing Customer IDs:",
      sales["Customer ID"].isna().sum())

print("\n6. REVENUE VALIDATION")
revenue = (sales["Quantity"] * sales["Price"]).sum()

print("Total sales revenue:", round(revenue, 2))

print("\nR7 AUDIT COMPLETED!")
