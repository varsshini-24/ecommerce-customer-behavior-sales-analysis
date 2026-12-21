-- ============================================================================
-- E-Commerce Customer Behavior & Sales Analysis
-- File: sql/basic_analysis.sql
-- Purpose: Core business KPIs, revenue trends, product/country/customer
--          rankings, and shopping behavior analysis on the cleaned sales table.
-- Database: ecommerce_analytics (MySQL 8.0+)
-- Note: Recreated to match the existing schema in advanced_analysis.sql and
--       the analytical definitions established in src/eda.py.
-- ============================================================================

-- 1. Select the ecommerce_analytics database
USE ecommerce_analytics;

-- 2. Display sample sales records
SELECT *
FROM sales
LIMIT 10;

-- 3. Count total valid sales records
SELECT
    COUNT(*) AS Total_Valid_Sales_Records
FROM sales;

-- 4. Calculate gross sales revenue
SELECT
    ROUND(SUM(TotalAmount), 2) AS Gross_Sales_Revenue
FROM sales;

-- 5. Calculate total distinct orders
SELECT
    COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM sales;

-- 6. Calculate total known customers (excluding NULL CustomerIDs)
SELECT
    COUNT(DISTINCT CustomerID) AS Known_Customers
FROM sales
WHERE CustomerID IS NOT NULL;

-- 7. Calculate distinct product codes
SELECT
    COUNT(DISTINCT StockCode) AS Distinct_Product_Codes
FROM sales;

-- 8. Calculate total quantity sold
SELECT
    SUM(Quantity) AS Total_Quantity_Sold
FROM sales;

-- 9. Calculate average order value (Gross Sales Revenue / Distinct Orders)
SELECT
    ROUND(
        SUM(TotalAmount) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS Average_Order_Value
FROM sales;

-- 10. Calculate total countries
SELECT
    COUNT(DISTINCT Country) AS Total_Countries
FROM sales;

-- 11. Calculate monthly revenue (chronological order)
SELECT
    YearMonth,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(TotalAmount), 2) AS Monthly_Revenue
FROM sales
GROUP BY YearMonth
ORDER BY YearMonth ASC;

-- 12. Calculate yearly revenue
SELECT
    Year,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(TotalAmount), 2) AS Yearly_Revenue
FROM sales
GROUP BY Year
ORDER BY Year ASC;

-- 13. Calculate country-wise revenue (all 38 countries)
SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Known_Customers,
    ROUND(SUM(TotalAmount), 2) AS Country_Revenue,
    ROUND(
        SUM(TotalAmount) / NULLIF((SELECT SUM(TotalAmount) FROM sales), 0) * 100,
        2
    ) AS Revenue_Share_Pct
FROM sales
GROUP BY Country
ORDER BY Country_Revenue DESC;

-- 14. Identify the top 10 countries by revenue
SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(TotalAmount), 2) AS Country_Revenue,
    ROUND(
        SUM(TotalAmount) / NULLIF((SELECT SUM(TotalAmount) FROM sales), 0) * 100,
        2
    ) AS Revenue_Share_Pct
FROM sales
GROUP BY Country
ORDER BY Country_Revenue DESC
LIMIT 10;

-- 15. Identify the top 10 products by revenue
--     Uses provisional product-code filter matching src/eda.py & advanced_analysis.sql
SELECT
    Description,
    ROUND(SUM(TotalAmount), 2) AS Product_Revenue,
    SUM(Quantity) AS Units_Sold
FROM sales
WHERE StockCode REGEXP '^[0-9]{5}[A-Za-z]*$'
GROUP BY Description
ORDER BY Product_Revenue DESC
LIMIT 10;

-- 16. Identify the top 10 products by quantity sold
--     Uses provisional product-code filter matching src/eda.py & advanced_analysis.sql
SELECT
    Description,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(TotalAmount), 2) AS Product_Revenue
FROM sales
WHERE StockCode REGEXP '^[0-9]{5}[A-Za-z]*$'
GROUP BY Description
ORDER BY Units_Sold DESC
LIMIT 10;

-- 17. Identify the top 10 known customers by revenue
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    SUM(Quantity) AS Total_Units,
    ROUND(SUM(TotalAmount), 2) AS Total_Spending,
    ROUND(
        SUM(TotalAmount) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS Customer_AOV
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Spending DESC
LIMIT 10;

-- 18. Analyze orders by day of week (Monday through Sunday order)
SELECT
    DayOfWeek,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(TotalAmount), 2) AS Total_Revenue
FROM sales
GROUP BY DayOfWeek
ORDER BY FIELD(
    DayOfWeek,
    'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'
);

-- 19. Analyze orders by hour of day (chronological order)
SELECT
    Hour,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(TotalAmount), 2) AS Total_Revenue
FROM sales
GROUP BY Hour
ORDER BY Hour ASC;

-- 20. Consolidated KPI summary
SELECT
    COUNT(*) AS Total_Valid_Sales_Records,
    ROUND(SUM(TotalAmount), 2) AS Gross_Sales_Revenue,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Known_Customers,
    COUNT(DISTINCT StockCode) AS Distinct_Product_Codes,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(
        SUM(TotalAmount) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS Average_Order_Value,
    COUNT(DISTINCT Country) AS Total_Countries
FROM sales;
