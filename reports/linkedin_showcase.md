# LinkedIn Final Project Showcase — E-Commerce Customer Behavior & Sales Analysis

## Recommended Post Copy

Excited to share my end-to-end **Data Analytics Portfolio Project**: **E-Commerce Customer Behavior & Sales Analysis**!

Over the past weeks, I analyzed **541,909 raw transactions** from the **UCI Online Retail Dataset** (Dec 2010 – Dec 2011) to answer core business questions around revenue seasonality, market concentration, customer retention, and shopping behavior.

### Tech Stack
Python (Pandas, NumPy, Matplotlib, Seaborn) • MySQL 8.0 • Microsoft Excel (Power Query, Data Model, DAX, PivotTables & Slicers) • Power BI (Star Schema, TMDL/PBIP, DAX)

### End-to-End Workflow
1️⃣ **Data Cleaning & Reconciliation (Python):** Reduced 541,909 raw records to **524,878 valid sales lines** after removing 5,268 exact duplicates, isolating 10,587 returns/cancellations (−£893.98K), and flagging 1,176 invalid records — reconciling every single row with zero unexplained loss.  
2️⃣ **SQL Analytics (MySQL 8.0):** Built 20 core KPI & ranking queries, CTEs, window functions (`LAG`, running totals, `DENSE_RANK`), spend-tier segmentation, and a reusable `customer_rfm` view.  
3️⃣ **Excel Dashboard — Teal & Mint Theme:** Built a compact, single-page interactive dashboard backed by Power Query, the Excel Data Model, 7+ DAX measures, 7 formula-linked KPI cards, 6 charts, and 3 synchronized slicers (Year, Month, Country).  
4️⃣ **Power BI Project — Burgundy & Ivory Theme:** Architected a 4-page star-schema report (`FactSales`, `DimDate`, `DimProduct`, `DimCustomer`, `DimCountry`) with 16+ DAX measures and a distinct editorial visual theme.

### Key Verified Findings
- **£10.64M** gross valid sales revenue | **19,960** orders | **£533.17** AOV | **38** countries  
- **November 2011** peaked at **£1.50M** (2.88× February's trough — noting Dec 2011 is a partial month ending Dec 9)  
- **United Kingdom** generated **84.59%** of revenue (£9.00M), signaling heavy domestic market concentration  
- **65.58% repeat customer rate** (2,845 of 4,338 known customers)  
- **RFM Segmentation:** **Champions (911 customers, 21%) generated 63.87% of known-customer spend (£5.68M)**, while **210 At-Risk customers (£387K historical spend)** represent an immediate win-back opportunity  
- **Peak Ordering Window:** **Thursday** at **12:00** (77.77% of orders fall between 10:00 and 15:00; zero Saturday orders — strong B2B pattern)  
- **Data Quality Catch:** Documented a 110-code case-sensitivity difference in distinct `StockCode`s between Python (`3,922`) and VertiPaq/DAX (`3,812`)!

### Key Skills Strengthened
Data cleaning & reconciliation • SQL window functions • Excel Data Model & DAX • Star-schema modeling • Cross-platform KPI validation • Executive dashboard UI/UX design • Analytical storytelling

Check out the full code, SQL scripts, Excel workbook, Power BI project, and documentation on GitHub: `[INSERT GITHUB REPOSITORY LINK]`

*(Note: Dataset is historical Dec 2010 – Dec 2011 gross valid sales; no profit/margin data is included.)*

#DataAnalytics #DataAnalyst #Python #Pandas #SQL #MySQL #MicrosoftExcel #PowerBI #DAX #RFM #EcommerceAnalytics #PortfolioProject #DataVisualization #EntryLevelAnalytics

---

## Recommended Screenshot Upload Order (LinkedIn Carousel / GitHub)

Showcase the **two intentionally distinct visual themes** cleanly:
1. **Excel Dashboard — Teal & Mint** (`reports/screenshots/excel_dashboard.png`) — Hero overview showing single-page interactivity
2. **Power BI — Executive Overview (Burgundy & Ivory)** *(capture after refreshing in Power BI Desktop)*
3. **Power BI — Customer Intelligence (RFM & Retention)**
4. **Power BI — Product & Market Performance**
5. **Power BI — Shopping Behavior (Day × Hour Heatmap)**
6. **Python EDA Highlight:** `reports/figures/rfm_segmentation.png` or `reports/figures/monthly_revenue.png`
