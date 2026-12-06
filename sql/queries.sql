-- 1. Total sales records
SELECT COUNT(*) AS total_records
FROM retail_sales;

-- 2. Total revenue in GBP
SELECT ROUND(SUM(SalesAmount_GBP), 2) AS total_revenue_gbp
FROM retail_sales;

-- 3. Total revenue in USD
SELECT ROUND(SUM(SalesAmount_USD), 2) AS total_revenue_usd
FROM retail_sales;

-- 4. Top 10 countries by revenue
SELECT
    country_name,
    ROUND(SUM(SalesAmount_GBP), 2) AS revenue_gbp
FROM retail_sales
GROUP BY country_name
ORDER BY revenue_gbp DESC
LIMIT 10;

-- 5. Top 10 products by quantity
SELECT
    Description,
    SUM(Quantity) AS total_quantity
FROM retail_sales
WHERE Description IS NOT NULL
GROUP BY Description
ORDER BY total_quantity DESC
LIMIT 10;

-- 6. Monthly revenue analysis
SELECT
    Year,
    Month,
    ROUND(SUM(SalesAmount_GBP), 2) AS monthly_revenue
FROM retail_sales
GROUP BY Year, Month
ORDER BY Year, Month;

-- 7. Top 10 customers by revenue
SELECT
    "Customer ID",
    Total_Orders,
    ROUND(Total_Revenue_GBP, 2) AS revenue_gbp
FROM customer_analytics
ORDER BY Total_Revenue_GBP DESC
LIMIT 10;

-- 8. Average customer order value
SELECT
    ROUND(AVG(Average_Order_Value), 2) AS avg_order_value
FROM customer_analytics;

-- 9. Sales and returns breakdown
SELECT
    record_type,
    COUNT(*) AS total_records,
    SUM(Quantity) AS total_quantity
FROM retail_sales
GROUP BY record_type;

-- 10. Customer country analysis
SELECT
    Country,
    COUNT(*) AS total_customers,
    ROUND(SUM(Total_Revenue_GBP), 2) AS revenue_gbp
FROM customer_analytics
GROUP BY Country
ORDER BY revenue_gbp DESC
LIMIT 10;
