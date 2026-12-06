CREATE TABLE "retail_sales" (
"Invoice" TEXT,
  "StockCode" TEXT,
  "Description" TEXT,
  "Quantity" INTEGER,
  "InvoiceDate" TEXT,
  "Price" REAL,
  "Customer ID" REAL,
  "Country" TEXT,
  "record_type" TEXT,
  "SalesAmount" REAL,
  "Year" INTEGER,
  "Month" INTEGER,
  "Day" INTEGER,
  "country_raw" TEXT,
  "country_name" TEXT,
  "region" TEXT,
  "rate_date" TEXT,
  "rate" REAL,
  "SalesAmount_GBP" REAL,
  "SalesAmount_USD" REAL
);
CREATE TABLE "customer_analytics" (
"Customer ID" REAL,
  "Total_Orders" INTEGER,
  "Total_Quantity" INTEGER,
  "Total_Revenue_GBP" REAL,
  "Total_Revenue_USD" REAL,
  "First_Purchase" TEXT,
  "Last_Purchase" TEXT,
  "Country" TEXT,
  "Average_Order_Value" REAL
);
