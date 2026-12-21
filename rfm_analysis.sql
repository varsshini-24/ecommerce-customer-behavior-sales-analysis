USE ecommerce_analytics;

CREATE OR REPLACE VIEW customer_rfm AS
SELECT
    CustomerID,
    DATEDIFF(
        (SELECT DATE_ADD(MAX(DATE(InvoiceDate)), INTERVAL 1 DAY)
         FROM sales),
        MAX(InvoiceDate)
    ) AS Recency,
    COUNT(DISTINCT InvoiceNo) AS Frequency,
    ROUND(SUM(TotalAmount), 2) AS Monetary
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID;
SELECT *
FROM customer_rfm
LIMIT 10;
SELECT COUNT(*) AS Total_Customers
FROM customer_rfm;
SELECT
    s.CustomerID,
    COUNT(DISTINCT s.StockCode) AS Unique_Products,
    r.Recency,
    r.Frequency,
    r.Monetary
FROM sales s
INNER JOIN customer_rfm r
    ON s.CustomerID = r.CustomerID
GROUP BY
    s.CustomerID,
    r.Recency,
    r.Frequency,
    r.Monetary
ORDER BY r.Monetary DESC
LIMIT 10;
USE ecommerce_analytics;

SELECT
    (SELECT COUNT(*) FROM sales) AS Total_Records,
    (SELECT ROUND(SUM(TotalAmount), 2)
     FROM sales) AS Total_Revenue,
    (SELECT COUNT(DISTINCT InvoiceNo)
     FROM sales) AS Total_Orders,
    (SELECT COUNT(*) FROM customer_rfm)
     AS Total_Customers;