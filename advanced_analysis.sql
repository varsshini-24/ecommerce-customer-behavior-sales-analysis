CREATE DATABASE IF NOT EXISTS ecommerce_analytics;

USE ecommerce_analytics;

SHOW DATABASES;
USE ecommerce_analytics;

CREATE TABLE IF NOT EXISTS sales (
    SaleID BIGINT AUTO_INCREMENT PRIMARY KEY,
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description VARCHAR(255),
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(12,4),
    CustomerID INT NULL,
    Country VARCHAR(100),
    TotalAmount DECIMAL(15,4),
    Year INT,
    Month INT,
    MonthName VARCHAR(15),
    YearMonth VARCHAR(7),
    Day INT,
    DayOfWeek VARCHAR(15),
    Hour INT,
    Quarter INT
);
USE ecommerce_analytics;

SELECT COUNT(*) AS Total_Records
FROM sales;
SELECT
    COUNT(*) AS Total_Records,
    ROUND(SUM(TotalAmount), 2) AS Total_Revenue,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Total_Customers,
    COUNT(DISTINCT StockCode) AS Total_Products,
    SUM(Quantity) AS Total_Quantity,
    COUNT(DISTINCT Country) AS Total_Countries
FROM sales;
SELECT COUNT(*) AS Invalid_Records
FROM sales
WHERE Quantity <= 0
   OR UnitPrice <= 0
   OR InvoiceNo LIKE 'C%';
SELECT *
FROM sales
LIMIT 10;
USE ecommerce_analytics;
SELECT
    YearMonth,
    ROUND(SUM(TotalAmount), 2) AS Revenue,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM sales
GROUP BY YearMonth
ORDER BY YearMonth;
SELECT
    Country,
    ROUND(SUM(TotalAmount), 2) AS Revenue
FROM sales
GROUP BY Country
ORDER BY Revenue DESC
LIMIT 10;
SELECT
    Description,
    ROUND(SUM(TotalAmount), 2) AS Revenue
FROM sales
WHERE StockCode REGEXP '^[0-9]{5}[A-Za-z]*$'
GROUP BY Description
ORDER BY Revenue DESC
LIMIT 10;
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(TotalAmount), 2) AS Total_Spending
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Spending DESC
LIMIT 10;
SELECT
    ROUND(
        SUM(TotalAmount) /
        COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Order_Value
FROM sales;
USE ecommerce_analytics;
WITH monthly_sales AS (
    SELECT
        YearMonth,
        SUM(TotalAmount) AS Revenue
    FROM sales
    GROUP BY YearMonth
),
revenue_growth AS (
    SELECT
        YearMonth,
        Revenue,
        LAG(Revenue) OVER (
            ORDER BY YearMonth
        ) AS Previous_Revenue
    FROM monthly_sales
)
SELECT
    YearMonth,
    ROUND(Revenue, 2) AS Revenue,
    ROUND(Previous_Revenue, 2) AS Previous_Revenue,
    ROUND(
        (Revenue - Previous_Revenue) /
        NULLIF(Previous_Revenue, 0) * 100, 2
    ) AS Growth_Percentage
FROM revenue_growth
ORDER BY YearMonth;
WITH monthly_sales AS (
    SELECT
        YearMonth,
        SUM(TotalAmount) AS Revenue
    FROM sales
    GROUP BY YearMonth
)
SELECT
    YearMonth,
    ROUND(Revenue, 2) AS Monthly_Revenue,
    ROUND(
        SUM(Revenue) OVER (
            ORDER BY YearMonth
        ), 2
    ) AS Cumulative_Revenue
FROM monthly_sales;
WITH country_sales AS (
    SELECT
        Country,
        SUM(TotalAmount) AS Revenue
    FROM sales
    GROUP BY Country
)
SELECT
    DENSE_RANK() OVER (
        ORDER BY Revenue DESC
    ) AS Revenue_Rank,
    Country,
    ROUND(Revenue, 2) AS Revenue,
    ROUND(
        Revenue / SUM(Revenue) OVER () * 100, 2
    ) AS Revenue_Share
FROM country_sales
ORDER BY Revenue_Rank;
WITH customer_orders AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Total_Orders
    FROM sales
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
)
SELECT
    COUNT(*) AS Total_Customers,
    SUM(
        CASE WHEN Total_Orders = 1
        THEN 1 ELSE 0 END
    ) AS One_Time_Customers,
    SUM(
        CASE WHEN Total_Orders > 1
        THEN 1 ELSE 0 END
    ) AS Repeat_Customers,
    ROUND(
        SUM(
            CASE WHEN Total_Orders > 1
            THEN 1 ELSE 0 END
        ) / COUNT(*) * 100, 2
    ) AS Repeat_Customer_Rate
FROM customer_orders;
WITH customer_spending AS (
    SELECT
        CustomerID,
        SUM(TotalAmount) AS Spending
    FROM sales
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
),
customer_category AS (
    SELECT
        CustomerID,
        Spending,
        CASE
            WHEN Spending >= 5000 THEN 'High Value'
            WHEN Spending >= 1000 THEN 'Medium Value'
            ELSE 'Low Value'
        END AS Customer_Type
    FROM customer_spending
)
SELECT
    Customer_Type,
    COUNT(*) AS Customer_Count,
    ROUND(SUM(Spending), 2) AS Total_Revenue,
    ROUND(AVG(Spending), 2) AS Average_Spending
FROM customer_category
GROUP BY Customer_Type
ORDER BY Total_Revenue DESC;