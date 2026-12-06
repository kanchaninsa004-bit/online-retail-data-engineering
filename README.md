
# Online Retail Data Engineering Project

## Project Overview
This project implements an end-to-end data
engineering pipeline using the Online Retail II
dataset.

## Technologies Used
- Python
- Pandas
- SQLite
- SQL
- VS Code

## Pipeline Steps
1. Data Extraction
2. Data Classification
3. Customer Processing
4. Non-Product Classification
5. Data Cleaning
6. Data Transformation
7. Data Quality Audit
8. Data Enrichment
9. Customer Analytics
10. SQL Database Loading
11. Final Database Validation

## Reference Data
- Country Region Mapping
- GBP to USD Exchange Rates
- Non-Product Stock Codes

## Output Files
- retail_r8_enriched.csv
- retail_r9_customers.csv
- retail_database.db

## Database Validation
- Retail Sales: 1,003,438 rows
- Customer Analytics: 5,852 rows
- Database Integrity: OK

## Execution
Run individual scripts from the project root:

python src/r8_enrichment.py
python src/r9_customer_analytics.py
python src/r10_sql_load.py
python src/r11_final_validation.py

## Testing

Run the project tests:
python -m pytest tests/ -v
