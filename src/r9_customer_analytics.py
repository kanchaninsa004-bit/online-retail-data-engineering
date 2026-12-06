
import pandas as pd
from pathlib import Path

BASE = Path("data/processed")

print("Loading R8 dataset...")

df = pd.read_csv(
    BASE / "retail_r8_enriched.csv",
    low_memory=False
)

# Remove records without Customer ID
df = df.dropna(subset=["Customer ID"])

# Customer-level analysis
customers = df.groupby("Customer ID").agg(
    Total_Orders=("Invoice", "nunique"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue_GBP=("SalesAmount_GBP", "sum"),
    Total_Revenue_USD=("SalesAmount_USD", "sum"),
    First_Purchase=("InvoiceDate", "min"),
    Last_Purchase=("InvoiceDate", "max"),
    Country=("Country", "first")
).reset_index()

# Average order value
customers["Average_Order_Value"] = (
    customers["Total_Revenue_GBP"] /
    customers["Total_Orders"]
)

# Sort by revenue
customers = customers.sort_values(
    "Total_Revenue_GBP",
    ascending=False
)

# Save customer report
output = BASE / "retail_r9_customers.csv"
customers.to_csv(output, index=False)

print("\n===== R9 CUSTOMER REPORT =====")
print("Total customers:", len(customers))
print("Total revenue:", round(
    customers["Total_Revenue_GBP"].sum(), 2
))
print("\nTop 10 customers:")
print(customers.head(10).to_string(index=False))

print("\nSaved:", output)
print("\nR9 CUSTOMER ANALYTICS COMPLETED!")
