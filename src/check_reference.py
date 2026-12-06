
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REF_DIR = BASE_DIR / "data" / "reference"

files = {
    "non_product_codes": "non_product_codes.csv",
    "fx_rates": "fx_rates_gbp_usd.csv",
    "country_region": "country_region.csv"
}

for name, filename in files.items():
    path = REF_DIR / filename

    df = pd.read_csv(path)

    print(f"\n--- {name} ---")
    print("Rows:", len(df))
    print("Columns:", df.columns.tolist())
    print(df.head())
