
import pandas as pd
from pathlib import Path

BASE = Path("data/processed")
REF = Path("data/reference")

print("Loading files...")

sales = pd.read_csv(
    BASE / "retail_r6_sales.csv"
)

country = pd.read_csv(
    REF / "country_region.csv"
)

fx = pd.read_csv(
    REF / "fx_rates_gbp_usd.csv"
)

# Clean country mapping
sales["Country"] = sales["Country"].str.strip()
country["country_raw"] = country["country_raw"].str.strip()

sales = sales.merge(
    country,
    left_on="Country",
    right_on="country_raw",
    how="left"
)

# Prepare dates
sales["InvoiceDate"] = pd.to_datetime(
    sales["InvoiceDate"],
    errors="coerce"
).dt.normalize()

fx["rate_date"] = pd.to_datetime(
    fx["rate_date"],
    errors="coerce"
).dt.normalize()

# Filter GBP to USD exchange rates
fx = fx[
    (fx["from_currency"] == "GBP") &
    (fx["to_currency"] == "USD")
].copy()

fx = fx.sort_values("rate_date")

# Match latest available rate on or before invoice date
sales = sales.sort_values("InvoiceDate")

sales = pd.merge_asof(
    sales,
    fx[["rate_date", "rate"]],
    left_on="InvoiceDate",
    right_on="rate_date",
    direction="backward"
)

# Calculate GBP and USD sales
sales["SalesAmount_GBP"] = (
    sales["Quantity"] * sales["Price"]
)

sales["SalesAmount_USD"] = (
    sales["SalesAmount_GBP"] * sales["rate"]
)

# Save enriched dataset
output = BASE / "retail_r8_enriched.csv"

sales.to_csv(output, index=False)

print("\n===== R8 REPORT =====")
print("Total rows:", len(sales))
print("Missing regions:", sales["region"].isna().sum())
print("Missing FX rates:", sales["rate"].isna().sum())
print("GBP Revenue:", round(sales["SalesAmount_GBP"].sum(), 2))
print("USD Revenue:", round(sales["SalesAmount_USD"].sum(), 2))

print("\nSaved:", output)
print("\nR8 ENRICHMENT COMPLETED!")
