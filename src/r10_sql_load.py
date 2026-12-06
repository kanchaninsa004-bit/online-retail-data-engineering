
import pandas as pd
import sqlite3
from pathlib import Path

BASE = Path("data/processed")
DB_PATH = BASE / "retail_database.db"

# Load enriched sales data
sales = pd.read_csv(
    BASE / "retail_r8_enriched.csv",
    low_memory=False
)

# Load customer analytics
customers = pd.read_csv(
    BASE / "retail_r9_customers.csv"
)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Load tables
sales.to_sql(
    "retail_sales",
    conn,
    if_exists="replace",
    index=False
)

customers.to_sql(
    "customer_analytics",
    conn,
    if_exists="replace",
    index=False
)

# Verify tables
cursor = conn.cursor()

for table in ["retail_sales", "customer_analytics"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(table, "rows:", cursor.fetchone()[0])

conn.close()

print("\nR10 SQL LOADING COMPLETED!")
print("Database saved:", DB_PATH)
