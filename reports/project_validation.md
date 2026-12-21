# Cross-Platform Validation Report — E-Commerce Customer Behavior & Sales Analysis

**Final Pre-Release Audit Date:** 2026-12-21  
**Dataset:** UCI Online Retail Dataset (`Dec 1, 2010 – Dec 9, 2011`)  
**Verification Legend:**
- `VERIFIED (AUTO)` — Independently executed and confirmed by automated script/visual inspection during audit.
- `CONFIRMED (MANUAL)` — Manually executed and confirmed by the user in MySQL Workbench / CLI.
- `VERIFIED (CASE DIFF)` — Verified; case-sensitivity difference between Python and SQL/BI engines root-caused and documented.
- `ISSUE NOTED` — File or visual caveat flagged for release readiness.

---

## 1. Data Cleaning Reconciliation (`src/data_cleaning.py`)

| Stage | Expected | Python Actual | Status |
| --- | ---: | ---: | --- |
| Original raw records | 541,909 | **541,909** | `VERIFIED (AUTO)` |
| Exact duplicate records removed | 5,268 | **5,268** | `VERIFIED (AUTO)` |
| Records after duplicate removal | 536,641 | **536,641** | `VERIFIED (AUTO)` |
| Cancellation / negative-quantity records | 10,587 | **10,587** (`-£893,979.73`) | `VERIFIED (AUTO)` |
| Invalid transactions (`UnitPrice <= 0` or `Qty <= 0`) | 1,176 | **1,176** | `VERIFIED (AUTO)` |
| Valid sales records (`cleaned_sales.csv`) | 524,878 | **524,878** | `VERIFIED (AUTO)` |
| Reconciliation (`524,878 + 10,587 + 1,176`) | 536,641 | **536,641** | `VERIFIED (AUTO)` |
| Customer analysis records (`customer_transactions.csv`) | 392,692 | **392,692** | `VERIFIED (AUTO)` |

---

## 2. Core KPI Cross-Platform Matrix (All 4 Platforms)

| Metric | Expected | Python (`Pandas`) | MySQL (`final_validation.sql`) | Excel (`Data Model / DAX`) | Power BI (Saved Screenshots) | Status |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Sales Lines (Valid)** | 524,878 | **524,878** (`VERIFIED AUTO`) | **524,878** (`CONFIRMED MANUAL`) | **524,878** (`VERIFIED AUTO`) | **524,878** (`5,24,878` `en-IN`, p4) | `PASS (ALL 4)` |
| **Gross Sales Revenue** | £10,642,110.80 | **£10,642,110.80** (`VERIFIED AUTO`) | **£10,642,110.80** (`CONFIRMED MANUAL`) | **£10,642,110.80** (`£10.64M` card) | **£10,642,110.80** (`£1,06,42,110.80` `en-IN`, p3) | `PASS (ALL 4)` |
| **Total Orders** | 19,960 | **19,960** (`VERIFIED AUTO`) | **19,960** (`CONFIRMED MANUAL`) | **19,960** (`VERIFIED AUTO`) | **19,960** (p3 & p4) | `PASS (ALL 4)` |
| **Known Customers** | 4,338 | **4,338** (`VERIFIED AUTO`) | **4,338** (`CONFIRMED MANUAL`) | **4,338** (`VERIFIED AUTO`) | **4,338** (p2 & p3) | `PASS (ALL 4)` |
| **Distinct Product Codes (Raw)** | 3,922 | **3,922** *(case-sensitive)* | — | — | — | `VERIFIED (CASE DIFF)` |
| **Normalized SKUs (`UPPER(TRIM)`)** | 3,812 | **3,812** (`VERIFIED AUTO`) | **3,812** (`CONFIRMED MANUAL`) | **3,812** (`VERIFIED AUTO`) | **3,812** (`StockCodeNorm`) | `PASS (ALL 4)` |
| **Total Quantity Sold** | 5,572,420 | **5,572,420** (`VERIFIED AUTO`) | **5,572,420** (`CONFIRMED MANUAL`) | **5,572,420** (`VERIFIED AUTO`) | **5,572,420** (`55,72,420` `en-IN`, p1!) | `PASS (ALL 4)` |
| **Average Order Value** | £533.17 | **£533.17** (`VERIFIED AUTO`) | **£533.17** (`CONFIRMED MANUAL`) | **£533.17** (`VERIFIED AUTO`) | **£533.17** (p1, p3 & p4) | `PASS (ALL 4)` |
| **Total Countries** | 38 | **38** (`VERIFIED AUTO`) | **38** (`CONFIRMED MANUAL`) | **38** (`VERIFIED AUTO`) | **38** (p1) | `PASS (ALL 4)` |
| **One-Time Customers** | 1,493 | **1,493** (`VERIFIED AUTO`) | — | — | **1,493** (`34.42%`, p2) | `PASS (Py/PBI)` |
| **Repeat Customers** | 2,845 | **2,845** (`VERIFIED AUTO`) | — | — | **2,845** (`65.58%`, p2) | `PASS (Py/PBI)` |
| **Repeat Customer Rate** | 65.58% | **65.58%** (`VERIFIED AUTO`) | — | — | **65.58%** (p2) | `PASS (Py/PBI)` |
| **Known Customer Revenue** | £8,887,208.89 | **£8,887,208.89** (`VERIFIED AUTO`) | — | — | **£8,887,208.89** (`£88,87,208.89`, p2; `(Blank)` excluded!) | `PASS (Py/PBI)` |

*Note:* Live MySQL execution (`sql/basic_analysis.sql`, `sql/advanced_analysis.sql`, `sql/rfm_analysis.sql` individually) was not independently re-executed by the agent because no MySQL password was stored; the **8-KPI `final_validation.sql` pass was manually confirmed by the user**.

---

## 3. Distinct Product Codes Discrepancy (`3,922` vs `3,812`)

- **Whitespace Check:** **`0` rows** have leading or trailing whitespace in `StockCode`.
- **Root Cause:** **`110` case-variant pairs** exist in the raw UCI dataset (e.g., `15056BL`/`15056bl`, `15056N`/`15056n`, `15056P`/`15056p`, `15060B`/`15060b`, `18098C`/`18098c`, `35809A`/`35809a`, `46776A`/`46776a`, `46776B`/`46776b`, `46776E`/`46776e`, `46776F`/`46776f`, `47518f`/`47518F`, `47559B`/`47559b`).
- **Python (`nunique()`):** Case-sensitive → **`3,922`**.
- **MySQL (`COUNT(DISTINCT UPPER(TRIM(StockCode)))` in `final_validation.sql`):** Case-insensitive → **`3,812`**.
- **Excel Data Model / Power BI (VertiPaq):** Case-insensitive → **`3,812`** (`StockCodeNorm`).
- **Resolution:** Original `StockCode` is preserved; normalized `StockCodeNorm` (`3,812` SKUs) is the cross-platform standard for KPI reporting.

---

## 4. Product Naming & Blank Customer Findings

1. **SKU `22197` (`SMALL POPCORN HOLDER` vs `POPCORN HOLDER`):**
   - `SMALL POPCORN HOLDER`: `20,149` units (`2010-12-01` – `2011-09-19`).
   - `POPCORN HOLDER`: `36,749` units (`2011-06-12` – `2011-12-09`).
   - Combined SKU `22197`: **`56,898` units** (`£51,334.47`, **#3 overall by quantity**).
   - Saved `powerbi_product_market.png` accurately combines both (`56,898`) under the label `SMALL POPCORN HOLDER` (note: updating canonical display name to `POPCORN HOLDER` requires refreshing the `DimProduct` M query in Desktop).
2. **Blank Customer Exclusion (`£1,754,901.91` / `132,186` NULL rows):**
   - Saved `powerbi_customer_intelligence.png` confirms **`(Blank)` is 100% excluded** from both Page 2 tables (`Top Known Customers` & `RFM Segment Performance`), matching **`4,338` customers / `£8,887,208.89`**.

---

## 5. RFM Segmentation Validation (Page 2 & Python)

| Segment | Expected | Python | Power BI (p2 screenshot) | Revenue (p2) | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| Champions | 911 | **911** | **911** | £5,676,143.38 | `PASS` |
| Other Customers | 1,812 | **1,812** | **1,812** | £1,070,080.02 | `PASS` |
| Potential Loyalists | 788 | **788** | **788** | £854,293.28 | `PASS` |
| Loyal Customers | 381 | **381** | **381** | £823,495.76 | `PASS` |
| At Risk Customers | 210 | **210** | **210** | £386,995.80 | `PASS` |
| New Customers | 236 | **236** | **236** | £76,200.65 | `PASS` |
| **Total** | **4,338** | **4,338** | **4,338** | **£8,887,208.89** | `PASS` |

---

## 6. Screenshot & Deliverable Audit Findings

| File | Status | Dimensions / Size | Audit Note |
| --- | --- | --- | --- |
| `reports/screenshots/excel_dashboard.png` | `VERIFIED (AUTO)` | `1783×1149` (132.3 KB) | Genuine Teal & Mint Excel dashboard, `5,572,420`, `Mon–Sun` incl. `Saturday = 0`, `Month 1–12` |
| `reports/screenshots/powerbi_executive_overview.png` | `VERIFIED (AUTO)` | `1431×806` (141.2 KB) | Recaptured! Shows **Page 1 (Executive Overview)**, Burgundy & Ivory, all 7 KPIs (`£10.64M`, `19,960`, `4,338`, `3,812`, `55,72,420`, `£533.17`, `38`), line & donut charts. |
| `reports/screenshots/powerbi_customer_intelligence.png` | `VERIFIED (AUTO)` | `1432×797` (161.1 KB) | Burgundy & Ivory, `(Blank)` excluded, exact KPIs & RFM |
| `reports/screenshots/powerbi_product_market.png` | `VERIFIED (AUTO)` | `1425×800` (153.1 KB) | Burgundy & Ivory, SKU-grouped (`56,898`); minor dark label on `£174.16K` bar & `SMALL POPCORN HOLDER` label |
| `reports/screenshots/powerbi_shopping_behavior.png` | `VERIFIED (AUTO)` | `1437×795` (138.6 KB) | Burgundy & Ivory, `Saturday = 0` present, dynamic Peak Day/Hour; heatmap cell shading is plain (no gradient fill) |
| `powerbi/Ecommerce_Analytics.pbix` | `VERIFIED (AUTO)` | `4,605.5 KB` (`4.50 MB`) | Canonical standalone PBIX (110 valid ZIP entries incl. theme & PBIR definition). Duplicate PBIP inside `reports/` excluded via `.gitignore` without deleting. |
| `final_validation.sql` | `VERIFIED (AUTO)` | Root dir (15 lines) | Exists at project root; all 8 KPIs manually confirmed passing by user; no credentials |

---

## 7. Analytical Limitations

1. Revenue represents **gross valid sales**, not net revenue (`returns.csv` totals `-£893,979.73`).
2. Customer analysis excludes `132,186` missing `CustomerID` rows (`£1,754,901.91`, `16.49%` of revenue).
3. Exact duplicate removal (`5,268` rows) may drop legitimate identical transaction lines recorded in the same minute.
4. Product rankings use provisional regex filtering (`^[0-9]{5}[A-Za-z]*$`).
5. Description-based grouping in Python/SQL/Excel splits renamed SKUs (e.g., `22197`); Power BI groups by `StockCodeNorm`.
6. Distinct product codes (`3,922` / `3,812`) include special transaction codes (`POST`, `DOT`, `M`, `AMAZONFEE`, etc.).
7. RFM segmentation uses custom scoring heuristics representing a static end-of-period snapshot (`2011-12-10`).
8. December 2011 is a partial month ending `2011-12-09`.
9. Cancellation/negative-quantity records mix customer returns with manual inventory adjustments.
10. Day-of-week and hour-of-day counts reflect cumulative historical orders rather than normalized daily averages.
11. The dataset is historical (2010–2011) and does not reflect current market conditions.
12. Power BI Desktop displays numbers using the host Windows locale (`en-IN` grouping, e.g., `5,24,878`, `£90,01,744.09`).
