USE ecommerce_analytics;

SELECT
    COUNT(*) AS Sales_Lines,
    ROUND(SUM(TotalAmount), 2) AS Gross_Revenue,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Known_Customers,
    COUNT(DISTINCT UPPER(TRIM(StockCode))) AS Normalized_SKUs,
    SUM(Quantity) AS Total_Quantity,
    ROUND(
        SUM(TotalAmount) /
        COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Order_Value,
    COUNT(DISTINCT Country) AS Total_Countries
FROM sales;