# Data Dictionary — E-Commerce Customer Behavior & Sales Analysis

This dictionary documents original columns, engineered features, output tables, and calculated KPI metrics across Python, MySQL, Excel, and Power BI.

---

## 1. Core Sales Table (`cleaned_sales.csv` / MySQL `sales` / Power BI `FactSales`)

**Grain:** One transaction line item (one product line on one invoice).  
**Rows:** `524,878` valid sales records.

### Original Columns (from UCI Online Retail Dataset)

| Column Name | Python Type | MySQL Type | Business Meaning | Missing Handling |
| --- | --- | --- | --- | --- |
| `InvoiceNo` | `string` | `VARCHAR(20)` | Unique invoice identifier (6-digit number). Prefix `'C'` indicated cancellation (removed to `returns.csv`). | 0 missing |
| `StockCode` | `string` | `VARCHAR(20)` | Product/item code (typically 5 digits with optional letter suffix; includes special codes such as `POST`, `DOT`, `M`). | 0 missing |
| `Description` | `object` / `string` | `VARCHAR(255)` | Product name / line-item description. | Raw missing (`1,454`) filled with `"Unknown Product"` (`0` in valid sales) |
| `Quantity` | `int64` | `INT` | Number of units sold per transaction line (`> 0` in valid sales). | 0 missing |
| `InvoiceDate` | `datetime64[ns]` | `DATETIME` | Timestamp of the invoice (`2010-12-01` to `2011-12-09`). | 0 missing |
| `UnitPrice` | `float64` | `DECIMAL(12,4)` | Price per unit in GBP (`£`, `> 0` in valid sales). | 0 missing |
| `CustomerID` | `Int64` (nullable) | `INT NULL` | Unique 5-digit customer identifier. | `132,186` NULLs kept in `cleaned_sales.csv`; excluded from `customer_transactions.csv` & RFM |
| `Country` | `object` / `string` | `VARCHAR(100)` | Country of customer/order (`38` distinct countries). | 0 missing |

### Engineered Features (Created in `src/data_cleaning.py`)

| Column Name | Python Type | MySQL Type | Formula / Derivation | Business Meaning |
| --- | --- | --- | --- | --- |
| `SaleID` | — (MySQL only) | `BIGINT AUTO_INCREMENT PK` | Auto-generated | Surrogate primary key in MySQL `sales` table |
| `TotalAmount` | `float64` | `DECIMAL(15,4)` | `Quantity * UnitPrice` | Gross line-item sales value in GBP (`£`) |
| `Year` | `int32` | `INT` | `InvoiceDate.dt.year` | Calendar year (`2010`, `2011`) |
| `Month` | `int32` | `INT` | `InvoiceDate.dt.month` | Calendar month number (`1`–`12`) for sorting |
| `MonthName` | `object` | `VARCHAR(15)` | `InvoiceDate.dt.month_name()` | Full month name (`January`–`December`) |
| `YearMonth` | `object` | `VARCHAR(7)` | `InvoiceDate.dt.strftime("%Y-%m")` | Sortable year-month label (`2010-12` to `2011-12`) |
| `Day` | `int32` | `INT` | `InvoiceDate.dt.day` | Day of month (`1`–`31`) |
| `DayOfWeek` | `object` | `VARCHAR(15)` | `InvoiceDate.dt.day_name()` | Weekday name (`Monday`–`Sunday`; no Saturday orders in dataset) |
| `Hour` | `int32` | `INT` | `InvoiceDate.dt.hour` | Hour of day (`0`–`23`; observed `6`–`20`) |
| `Quarter` | `int32` | `INT` | `InvoiceDate.dt.quarter` | Calendar quarter (`1`–`4`) |

---

## 2. RFM Customer Table (`rfm_customers.csv` / Power BI `DimCustomer`)

**Grain:** One row per known customer (`4,338` customers).  
**Reference Date:** `2011-12-10 00:00:00` (1 day after max `InvoiceDate` of `2011-12-09`).

| Column Name | Data Type | Definition |
| --- | --- | --- |
| `CustomerID` | `Int64` | Unique known customer identifier (Primary Key) |
| `Recency` | `int64` | Days since customer's most recent purchase (`reference_date - max(InvoiceDate)`) |
| `Frequency` | `int64` | Total distinct valid orders placed by the customer |
| `Monetary` | `float64` | Total gross spending (`SUM(TotalAmount)`) in GBP (`£`) |
| `R_Score` | `int64` | Recency quintile score (`1`–`5`, `5` = most recent) via `ceil(rank(ascending=False, pct=True) * 5)` |
| `F_Score` | `int64` | Frequency quintile score (`1`–`5`, `5` = most frequent) via `ceil(rank(pct=True) * 5)` |
| `M_Score` | `int64` | Monetary quintile score (`1`–`5`, `5` = highest spend) via `ceil(rank(pct=True) * 5)` |
| `RFM_Score` | `string` | Concatenated 3-digit score (e.g., `"555"`) |
| `Segment` | `string` | Rule-based segment: `Champions`, `At Risk Customers`, `Loyal Customers`, `New Customers`, `Potential Loyalists`, `Other Customers` |

---

## 3. Supporting Processed Tables

| File | Rows | Purpose |
| --- | ---: | --- |
| `data/processed/customer_transactions.csv` | `392,692` | Subset of `cleaned_sales.csv` where `CustomerID IS NOT NULL` |
| `data/processed/returns.csv` | `10,587` | Cancelled (`C*`) and negative-quantity transactions (`TotalAmount = -£893,979.73`) |
| `data/processed/invalid_transactions.csv` | `1,176` | Non-return transactions with `UnitPrice <= 0` or `Quantity <= 0` |

---

## 4. Key Calculated Metrics (KPIs & DAX Measures)

| Metric | Formula | Unfiltered Baseline |
| --- | --- | ---: |
| **Gross Sales Revenue** | `SUM(TotalAmount)` | `£10,642,110.80` |
| **Total Orders** | `DISTINCTCOUNT(InvoiceNo)` | `19,960` |
| **Known Customers** | `DISTINCTCOUNT(CustomerID)` where `CustomerID IS NOT NULL` | `4,338` |
| **Distinct Product Codes** | `DISTINCTCOUNT(StockCode)` | `3,922` |
| **Total Quantity Sold** | `SUM(Quantity)` | `5,572,420` |
| **Average Order Value (AOV)** | `Gross Sales Revenue / Total Orders` | `£533.17` |
| **Total Countries** | `DISTINCTCOUNT(Country)` | `38` |
| **Repeat Customers** | Customers with `DISTINCTCOUNT(InvoiceNo) > 1` | `2,845` |
| **One-Time Customers** | Customers with `DISTINCTCOUNT(InvoiceNo) = 1` | `1,493` |
| **Repeat Customer Rate** | `Repeat Customers / Known Customers` | `65.58%` |
| **MoM Revenue Growth %** | `(Current Month Rev − Prior Month Rev) / Prior Month Rev` | Varies by month |
| **Customer Revenue Contribution** | `SUM(TotalAmount)` for known customers / total Gross Sales Revenue | `83.51%` (`£8,887,208.89`) |
