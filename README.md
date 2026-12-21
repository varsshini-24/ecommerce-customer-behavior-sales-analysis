# E-Commerce Customer Behavior & Sales Analysis

An end-to-end **Data Analytics Portfolio Project** built on the **UCI Online Retail Dataset** (`541,909` raw transactions, **£10.64M** gross valid sales across **38 countries**, Dec 2010 – Dec 2011).

This project demonstrates a complete analytics lifecycle across **Python**, **MySQL**, **Microsoft Excel**, and **Power BI**, featuring **two intentionally distinct dashboard visual identities**:
- **Excel Dashboard — Teal & Mint Theme** (`#125B5C`, `#087F80`, `#62B5AE`, `#E6F2EF`)
- **Power BI Project — Burgundy & Ivory Theme** (`#651D32`, `#A64D64`, `#D9A5B3`, `#F8F5EF`, `#B89562`)

---

## Project Architecture

```mermaid
flowchart LR
    A["Raw Dataset<br/>Online Retail.xlsx<br/>(541,909 rows)"] --> B["Python ETL<br/>src/data_cleaning.py"]
    B --> C["Processed CSVs<br/>cleaned_sales (524,878)<br/>customer_tx (392,692)<br/>returns (10,587)<br/>invalid (1,176)"]
    C --> D["Python EDA & RFM<br/>src/eda.py<br/>10 PNG Charts + rfm_customers.csv"]
    C --> E["MySQL 8.0<br/>ecommerce_analytics<br/>basic / advanced / rfm SQL"]
    C --> F["Microsoft Excel<br/>Power Query + Data Model + DAX<br/>Teal & Mint Dashboard"]
    C --> G["Power BI (PBIP / TMDL)<br/>Star Schema + 18 DAX Measures<br/>Burgundy & Ivory (4 Pages)"]
```

---

## Key Performance Indicators (Verified Baseline)

| KPI | Verified Value | Notes |
| --- | ---: | --- |
| **Gross Sales Revenue** | **£10,642,110.80** | `524,878` valid sales lines (excludes `-£893.98K` returns) |
| **Total Orders** | **19,960** | Distinct `InvoiceNo` |
| **Known Customers** | **4,338** | Excludes `132,186` guest/NULL rows (`£1,754,901.91` / `16.49%`) |
| **Distinct Product Codes** | **3,812** *(normalized)* / **3,922** *(raw)* | `110` case-variant pairs (`UPPER(TRIM(StockCode))` standard across SQL/Excel/PBI) |
| **Total Quantity Sold** | **5,572,420** | Total units across valid sales |
| **Average Order Value (AOV)** | **£533.17** | Gross Sales Revenue ÷ Total Orders |
| **Total Countries** | **38** | UK = `84.59%` (`£9,001,744.09`) |
| **Repeat Customer Rate** | **65.58%** | `2,845` repeat vs `1,493` one-time known customers |

---

## Business Problem & Objectives

A UK-based online retailer selling gifts and homeware (heavily B2B/wholesale) needs clear visibility into:
1. Monthly revenue trends, seasonality, and peak growth periods.
2. Geographic revenue concentration and top international growth markets.
3. Top-performing products by revenue and unit volume (excluding postage/fee codes).
4. Customer loyalty, spending distribution, and RFM segmentation for retention & win-back targeting.
5. Peak purchasing days and hours to guide staffing and operational scheduling.

---

## Dataset Source & Attribution

- **Source:** UCI Machine Learning Repository — *Online Retail Dataset* (`data/Online Retail.xlsx`)
- **Period:** December 1, 2010 – December 9, 2011 *(note: Dec 2011 is a partial month)*
- **Citation:** Chen, D., Sain, S. L., & Guo, K. (2012). *Data mining for the online retail industry: A case study of RFM model-based customer segmentation using data mining.* Journal of Database Marketing & Customer Strategy Management.

---

## Technology Stack

- **Data Engineering & EDA:** Python 3.12, Pandas, NumPy, Matplotlib, Seaborn, OpenPyXL
- **Relational Database & SQL:** MySQL 8.0, `mysql-connector-python`, SQLAlchemy (CTEs, Window Functions, `DENSE_RANK`, `LAG`, Views)
- **Spreadsheets & BI:** Microsoft Excel (Power Query, Data Model, DAX, PivotTables, Synchronized Slicers, `pywin32` COM automation)
- **Interactive BI:** Power BI Desktop (`PBIP` / `TMDL` Star Schema, 18 DAX Measures, custom Burgundy & Ivory theme JSON)
- **Version Control & Docs:** Git / GitHub, Markdown, Mermaid

---

## Project Structure

```text
Ecommerce-Analytics/
├── data/
│   ├── Online Retail.xlsx                  (raw dataset — ignored in Git)
│   └── processed/
│       ├── cleaned_sales.csv               (524,878 valid sales — ignored in Git)
│       ├── customer_transactions.csv       (392,692 known-customer rows — ignored in Git)
│       ├── returns.csv                     (10,587 cancellations & negative qty)
│       ├── invalid_transactions.csv        (1,176 invalid records)
│       └── rfm_customers.csv               (4,338 scored customers)
├── src/
│   ├── data_cleaning.py                    (ETL, validation & feature engineering)
│   ├── eda.py                              (KPIs, charts, repeat & RFM analysis)
│   ├── mysql_connection.py                 (secure getpass connection test)
│   └── import_sales.py                     (chunked MySQL loader)
├── sql/
│   ├── basic_analysis.sql                  (20 core KPI & ranking queries)
│   ├── advanced_analysis.sql               (CTEs, LAG, running totals, tiers)
│   └── rfm_analysis.sql                    (customer_rfm view & validation)
├── powerbi/                                (canonical Power BI folder)
│   ├── burgundy_ivory_theme.json           (custom Burgundy & Ivory theme)
│   ├── Ecommerce_Analytics.pbix            (standalone report — 4.50 MB)
│   ├── Ecommerce_Analytics.pbip            (editable Power BI Project entry point)
│   ├── Ecommerce_Analytics.SemanticModel/  (TMDL star schema + 21 DAX measures)
│   ├── Ecommerce_Analytics.Report/         (4 widescreen PBIR pages, 95 visuals)
│   └── README_POWERBI.md                   (setup & model guide)
├── reports/
│   ├── figures/                            (10 Python EDA charts)
│   ├── screenshots/
│   │   ├── excel_dashboard.png             (Teal & Mint Excel dashboard)
│   │   ├── powerbi_executive_overview.png  (Burgundy & Ivory — Page 1)
│   │   ├── powerbi_customer_intelligence.png (Burgundy & Ivory — Page 2)
│   │   ├── powerbi_product_market.png      (Burgundy & Ivory — Page 3)
│   │   └── powerbi_shopping_behavior.png   (Burgundy & Ivory — Page 4)
│   ├── Ecommerce_Analysis.xlsx             (completed Teal & Mint Excel workbook)
│   ├── data_quality_report.md
│   ├── data_dictionary.md
│   ├── business_insights.md
│   ├── project_validation.md
│   ├── project_summary.md
│   ├── linkedin_showcase.md
│   ├── resume_content.md
│   └── interview_preparation.md
├── final_validation.sql                    (8-KPI live MySQL check — all passed)
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
└── PROJECT_PROGRESS.md
```

---

## Excel Dashboard — Teal & Mint Theme

Built in [`reports/Ecommerce_Analysis.xlsx`](reports/Ecommerce_Analysis.xlsx) using `pywin32` Excel COM automation to safely preserve **Power Query**, the **embedded Data Model**, and all original worksheets (`Sales_Data`, `Monthly_Analysis`, `Country_Analysis`, `Product_Analysis`, `Customer_Analysis`, `Shopping_Analysis`, `Hourly_Analysis`).

- **7 Dynamic KPI Cards** linked to DAX measures in `_Dashboard_Engine`
- **6 Teal Charts** in a balanced 2×3 layout (Monthly Revenue, Top 10 Countries, Top 10 Products, Top 10 Known Customers, Orders by Day of Week, Orders by Hour)
- **3 Synchronized Data Model Slicers** (`Year`, `Month`, `Country`) styled with custom `TealMintSlicer` style and regression-tested across filter states

![Excel Dashboard — Teal & Mint Theme](reports/screenshots/excel_dashboard.png)

---

## Power BI Report — Burgundy & Ivory Theme

Delivered in the canonical **`powerbi/`** folder as both a standalone **[`Ecommerce_Analytics.pbix`](powerbi/Ecommerce_Analytics.pbix)** (`4.50 MB`) and an editable **Power BI Project (`PBIP` / `TMDL` / `PBIR`)** in [`powerbi/Ecommerce_Analytics.pbip`](powerbi/Ecommerce_Analytics.pbip) with custom theme [`powerbi/burgundy_ivory_theme.json`](powerbi/burgundy_ivory_theme.json).

- **Star Schema:** `FactSales` → `DimDate`, `DimWeekday` (Mon–Sun incl. Saturday = `0`), `DimProduct` (normalized uppercase `StockCodeNorm`, `3,812` SKUs), `DimCustomer` (`rfm_customers.csv`), `DimCountry` + `_Measures`.
- **4 Interactive Pages (16:9 Widescreen):**

### 1. Executive Overview
![Power BI — Executive Overview](reports/screenshots/powerbi_executive_overview.png)

### 2. Customer Intelligence
![Power BI — Customer Intelligence](reports/screenshots/powerbi_customer_intelligence.png)

### 3. Product & Market Performance
![Power BI — Product & Market Performance](reports/screenshots/powerbi_product_market.png)

### 4. Shopping Behavior
![Power BI — Shopping Behavior](reports/screenshots/powerbi_shopping_behavior.png)

See [`powerbi/README_POWERBI.md`](powerbi/README_POWERBI.md) for data-model notes, filter behavior (dynamic vs static historical RFM), and Power BI Desktop setup details.

---

## Key Business Insights

1. **Seasonal Q4 Surge:** **November 2011** peaked at **£1,503,866.78** (`2.88×` February's trough of `£522,545.56`). Sep–Nov captured **34.87%** of total gross sales.
2. **UK Market Concentration:** The **United Kingdom** generated **£9,001,744.09 (84.59%)**, while the Netherlands (`£285.4K`), EIRE (`£283.1K`), Germany (`£228.7K`), and France (`£209.6K`) lead international demand.
3. **Pareto Customer Value:** **Champions (`911` customers, `21.0%`) generated `£5.68M` (`63.87%` of known-customer spend)**; `274` High-Value accounts (`≥ £5,000`) drove `53.91%`.
4. **Actionable Win-Back Pool:** **At Risk Customers (`210` accounts, ~`130` days inactive)** represent `£387K` in historical spend.
5. **B2B Shopping Cadence:** **Thursday** (`4,246` orders) and **12:00** (`3,220` orders) are peak windows; **77.77%** of orders occur between `10:00` and `15:00`, with **zero Saturday orders**.
6. **Product Leaders (regex-filtered):** `REGENCY CAKESTAND 3 TIER` leads revenue (`£174,156.54`); `PAPER CRAFT , LITTLE BIRDIE` leads volume (`80,995` units).

### RFM Customer Segmentation (Reference Date: `2011-12-10`)

| Segment | Customers | Total Spend (£) | Avg Orders | Avg Recency (Days) |
| --- | ---: | ---: | ---: | ---: |
| **Champions** | 911 | £5,676,143.38 | 11.50 | 12.8 |
| **Other Customers** | 1,812 | £1,070,080.02 | 1.41 | 177.2 |
| **Potential Loyalists** | 788 | £854,293.28 | 2.41 | 30.4 |
| **Loyal Customers** | 381 | £823,495.76 | 5.80 | 39.5 |
| **At Risk Customers** | 210 | £386,995.80 | 5.52 | 129.9 |
| **New Customers** | 236 | £76,200.65 | 1.00 | 19.4 |

---

## Reproduction Steps

1. **Create environment & install packages:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Download the UCI Online Retail Dataset** from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail) and save it at `data/Online Retail.xlsx` (excluded from Git via `.gitignore`).
3. **Regenerate processed datasets & EDA outputs:**
   ```powershell
   python src/data_cleaning.py
   python src/eda.py
   ```
   *(Recreates `cleaned_sales.csv`, `customer_transactions.csv`, `returns.csv`, `invalid_transactions.csv`, `rfm_customers.csv`, and all 10 charts in `reports/figures/`.)*
4. **MySQL Analysis & Validation:**
   - Configure local credentials (see `.env.example`; never commit real passwords).
   - Run `python src/mysql_connection.py` and `python src/import_sales.py`.
   - Execute `sql/basic_analysis.sql`, `sql/advanced_analysis.sql`, `sql/rfm_analysis.sql`, and `final_validation.sql` (all 8 KPIs verified passing).
5. **Excel & Power BI:** Open [`reports/Ecommerce_Analysis.xlsx`](reports/Ecommerce_Analysis.xlsx) or [`powerbi/Ecommerce_Analytics.pbix`](powerbi/Ecommerce_Analytics.pbix) (or [`powerbi/Ecommerce_Analytics.pbip`](powerbi/Ecommerce_Analytics.pbip) for source-controlled PBIP editing). If refreshing locally, ensure `data/processed/cleaned_sales.csv` and `rfm_customers.csv` exist first.

---

## Documentation Index

- [`reports/data_quality_report.md`](reports/data_quality_report.md) — Cleaning reconciliation & limitations
- [`reports/data_dictionary.md`](reports/data_dictionary.md) — Original columns, engineered features & KPI formulas
- [`reports/business_insights.md`](reports/business_insights.md) — Deep-dive findings & recommendations
- [`reports/project_validation.md`](reports/project_validation.md) — Cross-platform validation matrix & `StockCode` case-sensitivity note
- [`reports/project_summary.md`](reports/project_summary.md) — Final completion & QA summary
- [`reports/linkedin_showcase.md`](reports/linkedin_showcase.md) • [`reports/resume_content.md`](reports/resume_content.md) • [`reports/interview_preparation.md`](reports/interview_preparation.md)

---

## Limitations & Future Improvements

- Revenue reflects **gross valid sales**, not net revenue; no cost/margin/profit data exists.
- `25.18%` of valid lines (`£1.75M`) lack a `CustomerID` and are excluded from RFM.
- December 2011 ends on December 9, affecting monthly trend comparisons.
- **Future work:** Net revenue matching of cancellations, dynamic cohort retention curves, market-basket analysis, upstream `StockCode` case normalization, and scheduled pipeline refreshes.
