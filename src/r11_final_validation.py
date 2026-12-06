
import sqlite3
from pathlib import Path

DB_PATH = Path("data/processed/retail_database.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("===== FINAL DATABASE VALIDATION =====")

# Check tables
cursor.execute("""
SELECT name FROM sqlite_master
WHERE type='table'
""")

tables = cursor.fetchall()
print("\nTables found:", tables)

# Check row counts
for table in ["retail_sales", "customer_analytics"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(f"{table}: {cursor.fetchone()[0]} rows")

# Check database integrity
cursor.execute("PRAGMA integrity_check")
result = cursor.fetchone()[0]
print("\nDatabase integrity:", result)

# Check top customers
cursor.execute("""
SELECT * FROM customer_analytics
ORDER BY Total_Revenue_GBP DESC
LIMIT 5
""")

print("\nTop 5 customers:")
for row in cursor.fetchall():
    print(row)

conn.close()

print("\nR11 FINAL VALIDATION COMPLETED!")
