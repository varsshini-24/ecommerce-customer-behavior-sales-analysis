# Interview Preparation Guide — E-Commerce Customer Behavior & Sales Analysis

---

## 1. 30-Second Elevator Pitch
> "I completed an end-to-end analytics project on the UCI Online Retail dataset—over 541,000 raw transactions totaling £10.64M in gross sales across 38 countries. I cleaned and reconciled the data in Python, built SQL KPIs and window-function analyses in MySQL, created a single-page Teal & Mint interactive Excel dashboard powered by Power Query, Data Model, and DAX, and architected a 4-page Burgundy & Ivory star-schema Power BI project. My main finding was extreme concentration: 84.59% of revenue came from the UK, November 2011 peaked at £1.50M, and just 21% of known customers ('Champions') generated 63.87% of known-customer spend."

---

## 2. 2-Minute Structured Walkthrough
1. **Business Problem:** A UK-based online retailer wanted to understand revenue seasonality, top markets and products, customer loyalty, and peak shopping windows to guide retention and inventory planning.
2. **Data Cleaning (Python):** Started with `541,909` rows. Removed `5,268` exact duplicates (`536,641` left), split out `10,587` returns/cancellations (`-£893.98K`) and `1,176` invalid records (`UnitPrice <= 0` or `Quantity <= 0`), leaving exactly `524,878` valid sales lines. Imputed `1,454` missing raw descriptions (`0` in valid sales) and kept `132,186` NULL `CustomerID` rows in sales KPIs while excluding them from customer-level RFM.
3. **Feature Engineering & EDA:** Created `TotalAmount`, `Year`, `Month`, `MonthName`, `YearMonth`, `Day`, `DayOfWeek`, `Hour`, and `Quarter`. Built 10 visual charts and performed RFM scoring (`4,338` known customers, `65.58%` repeat rate).
4. **MySQL Analytics:** Loaded the `524,878` valid rows into `ecommerce_analytics.sales`, built `basic_analysis.sql` (20 KPI/ranking queries), `advanced_analysis.sql` (CTEs, `LAG` MoM growth, running cumulative revenue, `DENSE_RANK` country share, spend tiers), and `rfm_analysis.sql` (`customer_rfm` view).
5. **Excel Dashboard (Teal & Mint):** Preserved Power Query and Excel Data Model in `Ecommerce_Analysis.xlsx`, added 7 DAX measures, built 7 synchronized Data Model PivotTables, 7 formula-linked KPI cards, 6 charts, and 3 shared slicers (`Year`, `Month`, `Country`).
6. **Power BI Project (Burgundy & Ivory):** Built a star schema (`FactSales`, `DimDate`, `DimProduct`, `DimCustomer`, `DimCountry`, `_Measures`) with 4 widescreen pages and a custom theme JSON.
7. **Cross-Platform QA:** Matched every headline KPI across tools and root-caused a `110`-code difference in distinct `StockCode`s (`3,922` case-sensitive in Python vs `3,812` case-insensitive in VertiPaq/DAX).

---

## 3. Technical Deep-Dives (Talking Points)

- **Analytical Workflow:** Raw Excel → Python ETL & EDA → Processed CSVs → MySQL Analysis → Excel Data Model Dashboard → Power BI Star-Schema Report → Cross-Platform Validation & Documentation.
- **Why Separate Returns & Invalid Records?** Mixing negative-quantity cancellations into gross sales distorts unit counts and order counts; separating them lets us reconcile `524,878 + 10,587 + 1,176 = 536,641` with zero data loss and transparently report gross sales (`£10.64M`) vs returns (`-£893.98K`).
- **SQL Highlights:** `NULLIF` to guard against division by zero, `REGEXP '^[0-9]{5}[A-Za-z]*$'` to filter non-product codes (`POST`, `DOT`, `M`), `LAG()` for MoM growth, `SUM() OVER (ORDER BY YearMonth)` for cumulative revenue, `DENSE_RANK()` for country revenue rank, `FIELD()` for Mon–Sun weekday sorting, and a reusable `customer_rfm` view.
- **Excel Dashboard Architecture:** Used a hidden `_Dashboard_Engine` sheet with 7 PivotTables all connected to `ThisWorkbookDataModel` so `Year`, `Month`, and `Country` slicers filter **all 7 KPI cards and all 6 charts simultaneously**—unlike legacy worksheet-cached PivotTables.
- **Power BI Star Schema & DAX:** Fact-to-dimension many-to-one single-direction relationships prevent ambiguity. `DimCustomer` holds static historical RFM attributes while `_Measures` provides dynamic `DISTINCTCOUNT`, `DIVIDE`, `CALCULATE`, `FILTER/ADDCOLUMNS` (repeat vs one-time), and `DATEADD` (MoM growth).
- **RFM Segmentation Rules:** Reference date `2011-12-10`. Quintile scores (`1`–`5`) via `ceil(rank(pct=True) * 5)`:
  - **Champions (`911`):** `R >= 4, F >= 4, M >= 4`
  - **At Risk (`210`):** `R <= 2, F >= 4`
  - **Loyal (`381`):** `F >= 4`
  - **New (`236`):** `R >= 4, Frequency == 1`
  - **Potential Loyalists (`788`):** `R >= 3, F >= 3`
  - **Other (`1,812`):** Remainder

---

## 4. 20 Frequently Asked Interview Questions & Answers

1. **Q: Why did you choose the UCI Online Retail dataset?**  
   *A:* It's realistic, messy (duplicates, missing Customer IDs, cancellations, fee codes), and rich enough to demonstrate ETL, SQL window functions, RFM segmentation, and BI modeling.
2. **Q: How did you handle the 135,080 missing CustomerIDs?**  
   *A:* I kept the `132,186` valid guest sales lines (`£1.75M`, `16.49%` of revenue) in `cleaned_sales.csv` so total sales KPIs stay accurate, but excluded them from `customer_transactions.csv` and RFM so unknown buyers don't collapse into one fake "customer."
3. **Q: Why isn't December 2011's drop alarming?**  
   *A:* Data ends on December 9, 2011—only 9 days vs. 30+ in prior months. Comparing partial months to full months without noting coverage creates false conclusions.
4. **Q: What's the difference between Gross Revenue and Net Revenue here?**  
   *A:* My headline `£10.64M` is gross valid sales excluding `10,587` cancellation/negative-quantity rows totaling `-£893,979.73`. Net revenue is lower, though negative-quantity rows also include non-customer inventory adjustments.
5. **Q: Why did Excel show 3,812 distinct product codes while Python showed 3,922?**  
   *A:* Python/Pandas `nunique()` is case-sensitive, whereas Excel Data Model and Power BI (VertiPaq) are case-insensitive. `110` codes differ only by letter case (e.g., `15056BL` vs `15056bl`).
6. **Q: Why filter `StockCode` with `^[0-9]{5}[A-Za-z]*$` for product rankings?**  
   *A:* Without filtering, non-merchandise charges like `POST` (postage), `DOT` (Dotcom postage), `M` (manual), and `AMAZONFEE` distort top-product lists.
7. **Q: What's the flaw with grouping products by `Description`?**  
   *A:* Minor typos or renamed descriptions split one SKU across multiple rows, while identical descriptions could merge distinct SKUs. Grouping by normalized `StockCode` with a canonical product name is stronger (which I implemented in Power BI `DimProduct`).
8. **Q: Why is average customer spend (£2,049) so much higher than the median (£669)?**  
   *A:* Right-skewed B2B/wholesale distribution. A small group of high-value buyers (like `14646` at `£280K`) pulls the mean up; the median better represents a typical customer.
9. **Q: How did you calculate Average Order Value (AOV)?**  
   *A:* `SUM(TotalAmount) / COUNT(DISTINCT InvoiceNo)` = `£10,642,110.80 / 19,960` = `£533.17`. Never average line-item totals or pre-averaged monthly AOVs (avoiding Simpson's paradox).
10. **Q: What happens when you remove exact duplicates?**  
    *A:* I dropped `5,268` exact duplicate rows. Limitation: legitimate identical items rung up in the same minute with the same price/quantity could be dropped if no line-item ID exists.
11. **Q: Why did you use `DENSE_RANK()` instead of `RANK()` for countries?**  
    *A:* `DENSE_RANK()` avoids skipping rank numbers after ties, keeping ranking tables clean and intuitive.
12. **Q: How do you handle division by zero in SQL and DAX?**  
    *A:* `NULLIF(denominator, 0)` in MySQL and `DIVIDE(numerator, denominator, 0)` in DAX.
13. **Q: Why did you separate `FactSales` and `DimDate` in Power BI?**  
    *A:* A star schema with a proper, contiguous `DimDate` table marked as a Date table enables accurate time-intelligence DAX (`DATEADD` for MoM growth) and clean chronological sorting (`MonthName` sorted by `Month`).
14. **Q: Why are RFM segments considered "static historical" in Power BI?**  
    *A:* `rfm_customers.csv` was scored once across the full Dec 2010–Dec 2011 window (`ref date = 2011-12-10`). If a user slices to `2011-Q1`, `DimCustomer[Segment]` still reflects end-of-year labels unless recalculated dynamically in DAX.
15. **Q: How do `Repeat Customers` work dynamically in DAX?**  
    *A:* Using `ADDCOLUMNS(VALUES(FactSales[CustomerID]), "@OrderCount", [Total Orders])` wrapped in `FILTER(..., [@OrderCount] > 1)` and `COUNTROWS(...)`, it recalculates within whatever date or country filter is active.
16. **Q: Why didn't your Excel slicers work on the original PivotTables in `Book1.xlsx`?**  
    *A:* Original PivotTables spanned 3 different PivotCaches (4 worksheet-cached, 2 Data Model-cached). Excel slicers can only sync across PivotTables sharing a common cache or Data Model.
17. **Q: Why did you avoid `openpyxl` when updating `Book1.xlsx`?**  
    *A:* `openpyxl` strips unsupported Excel features like Power Query connections, the embedded Data Model (`xl/model/item.data`), and slicers. Using `pywin32` Excel COM preserves everything safely.
18. **Q: What did the day-of-week & hour analysis reveal?**  
    *A:* Peak day is **Thursday (`4,246` orders)**, peak hour is **12:00 (`3,220` orders)**, `77.77%` of orders occur between 10:00 and 15:00, and **no Saturday orders exist**—classic B2B weekday ordering.
19. **Q: Which business action would you recommend first?**  
    *A:* Protect **Champions** (`911` customers = `63.87%` of known revenue) and run win-back outreach on **At Risk** (`210` customers, ~`130` days inactive, `£387K` historical spend)—highest near-term ROI.
20. **Q: What would you improve in Version 2?**  
    *A:* Add net revenue tracking (matching cancellations to original orders), build dynamic cohort retention curves, normalize `StockCode` case upstream in `data_cleaning.py`, and automate scheduled refreshes into MySQL + Power BI Service.

---

## 5. Limitations & Future Improvements
- **Limitations:** Gross vs. net revenue; no cost/margin data; `25.18%` missing `CustomerID`s; provisional regex product filter; description-based grouping quirks; custom RFM thresholds; partial Dec 2011; historical 2010–2011 data; cumulative order counts (not daily averages).
- **Future Improvements:** Net sales reconciliation, cohort retention heatmap, market-basket analysis (Apriori / product affinity), dynamic DAX RFM, customer LTV modeling, and automated data-refresh pipelines.
