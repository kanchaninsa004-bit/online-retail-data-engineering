
# ONLINE RETAIL DATA ENGINEERING PROJECT
## Final Results and Execution Report

---

## 1. Project Overview

This project implements an end-to-end data engineering
pipeline using the Online Retail II dataset.

The objective is to extract, classify, clean, transform,
validate, enrich and load retail transaction data into
a structured SQLite database.

The project also performs customer-level analytics and
converts GBP revenue into USD using reference exchange
rate data.

---

## 2. Technologies Used

- Python 3
- Pandas
- SQLite
- SQL
- VS Code
- CSV Data Processing

---

## 3. Data Sources

### Main Dataset
- File: online_retail_II.csv
- Location: data/raw/

### Reference Datasets
- country_region.csv
- fx_rates_gbp_usd.csv
- non_product_codes.csv

Location: data/reference/

---

## 4. Pipeline Execution Results

The following pipeline stages were implemented:

| Stage | Description | Status |
|---|---|---|
| R1 | Data Extraction | Completed |
| R2 | Data Classification | Completed |
| R3 | Customer Processing | Completed |
| R4 | Non-Product Classification | Completed |
| R5 | Data Cleaning | Completed |
| R6 | Data Transformation | Completed |
| R7 | Data Quality Audit | Completed |
| R8 | Data Enrichment | Completed |
| R9 | Customer Analytics | Completed |
| R10 | SQL Database Loading | Completed |
| R11 | Final Database Validation | Completed |

---

## 5. Data Cleaning Results

The R5 cleaning stage processed 1,061,585 product records from R4.

The cleaning process removed exact duplicate rows and records with non-positive quantities or prices.

| Metric | Result |
|---|---:|
| Input product records | 1,061,585 |
| Exact duplicate records removed | 34,223 |
| Invalid quantity/price records removed | 23,924 |
| Final cleaned records | 1,003,438 |
| Missing Customer IDs retained | 226,839 |

Missing Customer IDs were retained during cleaning.

Output file:

`data/processed/retail_r5_clean.csv`

---

## 6. Data Transformation Results

The R6 transformation stage generated separate sales, returns and invalid-price datasets.

| Metric | Result |
|---|---:|
| Valid sales records | 1,003,438 |
| Return records | 21,325 |
| Invalid price records | 5,992 |
| Missing Customer IDs in sales | 226,839 |

Classification rules:

- Sales: Quantity > 0 and Price > 0
- Returns: Quantity < 0
- Invalid price records: Price <= 0

Note: Returns and invalid-price records are generated using independent filters. These categories may overlap and should not be added together to calculate a total record count.

---

## 7. Data Quality Audit

The R7 audit checked duplicate records across the sales, returns and invalid datasets.

Sales-specific validation included quantity, price, invoice date and customer ID checks.

### Validation Results

| Check | Result |
|---|---:|
| Sales duplicates | 0 |
| Returns duplicates | 0 |
| Invalid records duplicates | 0 |
| Non-positive sales quantities | 0 |
| Non-positive sales prices | 0 |
| Invalid sales dates | 0 |
| Missing Customer IDs in sales | 226,839 |

Total Sales Revenue (GBP):

`19,657,410.92`

Revenue was calculated using:

`Quantity × Price`

The R7 data quality audit completed successfully.

## 8. Data Enrichment Results

The enrichment stage integrated country-region
mapping and GBP-to-USD exchange rate reference data.

### Enrichment Report

| Metric | Result |
|---|---:|
| Total rows | 1,003,438 |
| Missing regions | 0 |
| Missing FX rates | 0 |
| GBP Revenue | 19,657,410.92 |
| USD Revenue | 31,029,432.22 |

Output file:

data/processed/retail_r8_enriched.csv

---

## 9. Customer Analytics Results

Customer-level aggregation was performed using
the enriched retail dataset.

The analysis calculated:

- Total Orders
- Total Quantity
- Total Revenue in GBP
- Total Revenue in USD
- First Purchase Date
- Last Purchase Date
- Country
- Average Order Value

Total Customer Records:

5,852

Output file:

data/processed/retail_r9_customers.csv

---

## 10. SQL Database Loading

The processed datasets were successfully loaded
into an SQLite database.

### Database Tables

| Table Name | Number of Rows |
|---|---:|
| retail_sales | 1,003,438 |
| customer_analytics | 5,852 |

Database Location:

data/processed/retail_database.db

---

## 11. Final Database Validation

The final validation script checked the database
structure, table row counts and database integrity.

### Validation Results

- Retail sales table verified.
- Customer analytics table verified.
- Row counts successfully retrieved.
- Top 5 customers successfully retrieved.
- SQLite integrity check returned: OK.

Final Status: PASSED

---

## 12. Output Files

The following output files were generated:

| File | Description |
|---|---|
| retail_r5_clean.csv | Cleaned dataset |
| retail_r8_enriched.csv | Enriched sales dataset |
| retail_r9_customers.csv | Customer analytics |
| retail_database.db | SQLite database |

All files are stored in:

data/processed/

---

## 13. Conclusion

The Online Retail Data Engineering project
successfully implemented an end-to-end data
processing pipeline.

The project covered data extraction, classification,
cleaning, transformation, auditing, enrichment,
customer analytics and SQL database loading.

The final SQLite database contains 1,003,438 retail
sales records and 5,852 customer analytics records.

The database integrity check returned OK,
confirming successful database validation.

The project demonstrates practical implementation
of data engineering concepts using Python,
Pandas and SQLite.

---

## 14. Final Project Status

Overall Pipeline Status: COMPLETED

Database Loading: SUCCESSFUL

Database Integrity: OK

Customer Analytics: GENERATED

Final Validation: PASSED
