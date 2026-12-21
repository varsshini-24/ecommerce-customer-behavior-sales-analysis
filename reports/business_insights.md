# Business Insights & Strategic Recommendations

**Project:** E-Commerce Customer Behavior & Sales Analysis  
**Dataset:** UCI Online Retail Dataset (`524,878` valid sales lines, Dec 2010 – Dec 2011)  
**Currency:** British Pound Sterling (`GBP`, `£`)  
**Scope:** Gross valid sales revenue (excluding `10,587` returns/cancellations totaling `-£893,979.73` and `1,176` invalid records).

---

## 1. Executive KPI Summary

| KPI | Verified Value | Scope / Note |
| --- | ---: | --- |
| **Gross Sales Revenue** | **£10,642,110.80** | All valid sales lines (`524,878`) |
| **Total Orders** | **19,960** | Distinct `InvoiceNo` |
| **Known Customers** | **4,338** | Excludes `132,186` guest/NULL rows (`16.49%` of revenue) |
| **Distinct Product Codes** | **3,922** (case-sensitive) / **3,812** (case-insensitive) | `110` case-variant codes (e.g., `15056BL` vs `15056bl`) |
| **Total Quantity Sold** | **5,572,420** | Units across all valid sales |
| **Average Order Value (AOV)** | **£533.17** | Gross Sales Revenue ÷ Total Orders |
| **Total Countries** | **38** | Distinct market countries |
| **Repeat Customers** | **2,845 (65.58%)** | Known customers with >1 distinct order |
| **One-Time Customers** | **1,493 (34.42%)** | Known customers with exactly 1 order |

---

## 2. Revenue Trends & Seasonality

- **Year-over-Year Coverage:** `2010` (December only) recorded **£821,452.73** across `1,559` orders; `2011` (Jan 1 – Dec 9) recorded **£9,820,658.07** across `18,401` orders.
- **Peak Month:** **November 2011** generated **£1,503,866.78** (`2,769` orders) — a **2.88×** increase over the lowest full month.
- **Lowest Full Month:** **February 2011** generated **£522,545.56** (`1,100` orders).
- **Q4 Surge Pattern:** Revenue escalated sharply in September (**£1.06M**), October (**£1.15M**), and November (**£1.50M**), accounting for **34.87%** of full-dataset gross sales in just three months — consistent with seasonal gift/holiday wholesale stocking.
- **Partial Month Caveat:** December 2011 shows **£637,790.33** (`819` orders) only because the dataset terminates on **December 9, 2011**; it must **not** be interpreted as a revenue collapse.

| Year-Month | Gross Revenue (£) | Distinct Orders | Note |
| --- | ---: | ---: | --- |
| 2010-12 | £821,452.73 | 1,559 | Full month |
| 2011-01 | £689,811.61 | 1,086 | Full month |
| 2011-02 | £522,545.56 | 1,100 | Lowest full month |
| 2011-03 | £716,215.26 | 1,454 | Full month |
| 2011-04 | £536,968.49 | 1,246 | Full month |
| 2011-05 | £769,296.61 | 1,681 | Full month |
| 2011-06 | £760,547.01 | 1,533 | Full month |
| 2011-07 | £718,076.12 | 1,475 | Full month |
| 2011-08 | £757,841.38 | 1,361 | Full month |
| 2011-09 | £1,056,435.19 | 1,837 | Q4 ramp begins |
| 2011-10 | £1,151,263.73 | 2,040 | Pre-holiday peak |
| 2011-11 | £1,503,866.78 | 2,769 | **Highest month** |
| 2011-12 | £637,790.33 | 819 | **Partial (Dec 1–9 only)** |

---

## 3. Geographic Market Concentration

- **Extreme Domestic Concentration:** The **United Kingdom** generated **£9,001,744.09** (**84.59%** of gross sales), exposing the business to single-market demand and macroeconomic risk.
- **Top International Markets:**
  1. **Netherlands:** `£285,446.34` (`2.68%`)
  2. **EIRE (Ireland):** `£283,140.52` (`2.66%`)
  3. **Germany:** `£228,678.40` (`2.15%`)
  4. **France:** `£209,625.37` (`1.97%`)
  5. **Australia:** `£138,453.81` (`1.30%`)
- Combined, the remaining **37 international markets** contribute **£1,640,366.71 (15.41%)**, with the top 5 international markets alone capturing **69.81%** of all non-UK sales.

---

## 4. Product Performance (Provisional Standard Product Filter)

Excluding non-product codes (`POST`, `DOT`, `M`, `AMAZONFEE`, etc.; `2,374` rows / `£395,289.93`):
- **Top Revenue Product:** `REGENCY CAKESTAND 3 TIER` (**£174,156.54**)
- **Second Revenue & Top Quantity Product:** `PAPER CRAFT , LITTLE BIRDIE` (**£168,469.60**, **80,995 units**)
- **Consistent Core Sellers (Top 5 in both revenue and volume):** `WHITE HANGING HEART T-LIGHT HOLDER` (`£106,236.72`, `37,872` units), `JUMBO BAG RED RETROSPOT` (`£94,159.81`, `48,371` units), `MEDIUM CERAMIC TOP STORAGE JAR` (`£81,700.92`, `78,033` units), and `ASSORTED COLOUR BIRD ORNAMENT` (`£58,927.62`, `36,362` units).
- High-ticket home decor and gift items drive revenue, whereas low-unit-price novelty items (`WORLD WAR 2 GLIDERS ASSTD DESIGNS`, `54,951` units) drive fulfillment volume.

---

## 5. Customer Behavior & Spending Tiers

- **Identified Revenue Share:** Known customers (`4,338`) represent **£8,887,208.89 (83.51%)** of gross revenue; guest/untracked lines (`132,186` rows) account for **£1,754,901.91 (16.49%)**.
- **Strong Retention Base:** **2,845 repeat customers (65.58%)** vs. **1,493 one-time customers (34.42%)**, averaging **4.27 orders per known customer**.
- **Highly Skewed Spending Distribution:** Mean customer spend (**£2,048.69**) is **3.06×** the median (**£668.57**), signaling wholesale/B2B buyers alongside smaller retail customers.
- **Spending Tiers (matching `sql/advanced_analysis.sql`):**
  - **High Value (`≥ £5,000`):** `274` customers (`6.32%`) generate **£4,790,654.33** (`53.91%` of known-customer revenue!)
  - **Medium Value (`£1,000–£4,999`):** `1,390` customers (`32.04%`) generate **£2,991,432.26** (`33.66%`)
  - **Low Value (`< £1,000`):** `2,674` customers (`61.64%`) generate **£1,105,122.30** (`12.44%`)
- **Top Account:** Customer **`14646`** leads with **£280,206.02** across `73` orders, followed by `18102` (`£259,657.30`, `60` orders) and `17450` (`£194,390.79`, `46` orders). Note that customer `16446` (`£168,472.50`, `2` orders) and `12346` (`£77,183.60`, `1` order) reflect massive single-order wholesale purchases.

---

## 6. RFM Customer Segmentation (Static Historical Baseline)

*Reference Date: `2011-12-10` (1 day after final invoice).*

| Segment | Customers | % of Known Base | Total Gross Spend (£) | % of Known Spend | Avg Spend (£) | Avg Orders | Avg Recency (Days) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Champions** | 911 | 21.00% | £5,676,143.38 | **63.87%** | £6,230.67 | 11.50 | 12.8 |
| **Other Customers** | 1,812 | 41.77% | £1,070,080.02 | 12.04% | £590.55 | 1.41 | 177.2 |
| **Potential Loyalists** | 788 | 18.17% | £854,293.28 | 9.61% | £1,084.13 | 2.41 | 30.4 |
| **Loyal Customers** | 381 | 8.78% | £823,495.76 | 9.27% | £2,161.41 | 5.80 | 39.5 |
| **At Risk Customers** | 210 | 4.84% | £386,995.80 | 4.35% | £1,842.84 | 5.52 | 129.9 |
| **New Customers** | 236 | 5.44% | £76,200.65 | 0.86% | £322.88 | 1.00 | 19.4 |

**Key Takeaway:** Just **21.00% of known customers (`Champions`) drive 63.87% of known-customer gross sales (£5.68M)**, averaging `11.5` orders and purchasing within the last `13` days.

---

## 7. Shopping Behavior Patterns

- **Peak Day:** **Thursday** (`4,246` distinct orders), followed by Wednesday (`3,690`) and Tuesday (`3,554`). **No Saturday orders** appear in the dataset, and Sunday is lowest (`2,204` orders) — strongly characteristic of a B2B/wholesale operation running weekday business hours.
- **Peak Hour:** **12:00** (`3,220` distinct orders), with core activity concentrated between **10:00 and 15:00** (`15,523` orders — **77.77%** of all orders). Observed hours span `06:00` to `20:00`.

---

## 8. Evidence-Based Business Recommendations

1. **Protect & Reward Champions (`911` accounts, `63.87%` of known revenue):** Assign dedicated account management, early access to Q4 seasonal stock, and volume-tier loyalty terms to prevent churn among top B2B buyers.
2. **Launch Targeted Win-Back Campaigns for At Risk Customers (`210` accounts, `£387K` historical spend):** These customers historically averaged `5.5` orders and `£1,843` spend but have been inactive for ~`130` days. Trigger personalized outreach with restock reminders for their previously purchased categories.
3. **Convert Potential Loyalists (`788`) & New Customers (`236`):** Use automated 30-day post-purchase follow-ups and curated cross-sell bundles pairing top decor SKUs (`REGENCY CAKESTAND 3 TIER`, `WHITE HANGING HEART T-LIGHT HOLDER`).
4. **Diversify Beyond the UK (`84.59%` concentration):** Double down on proven European wholesale corridors (**Netherlands, EIRE, Germany, France**) plus **Australia** with localized shipping thresholds and trade promotions.
5. **Prepare Fulfillment & Inventory for Q4 & Peak Weekday Hours:** Ramp inventory procurement by August ahead of the Sep–Nov surge (**+188%** from Feb trough to Nov peak), and schedule warehouse staffing, server maintenance, and customer support outside the **Tue–Thu, 10:00–15:00** window.
6. **Close the Guest-Tracking Gap (`£1.75M` untracked revenue):** Incentivize account creation during checkout to reduce the `25.18%` missing `CustomerID` rate and enable full-population retention modeling.
7. **Investigate Returns & Cancellations (`-£893.98K`):** Separate genuine customer returns from manual inventory adjustments and audit high-value single-order reversals (e.g., matching bulk orders like `12346`/`16446`) before forecasting net revenue.

---

## 9. Key Analytical Limitations

- **Gross vs. Net Revenue:** Figures exclude returns and cancellations (`-£893,979.73`).
- **Missing Cost/Margin Data:** No COGS, discounts, or marketing spend exist; profit and ROI cannot be computed.
- **Historical Snapshot:** Dec 2010 – Dec 2011 data does not reflect current consumer behavior or post-2011 trade conditions.
- **Custom Rule-Based RFM:** Segment boundaries are custom heuristics; different thresholds will shift customer counts.
- **Historical Order Counts:** Day-of-week and hourly metrics show cumulative historical counts, not normalized average daily demand.
- **StockCode Normalization:** Case variants (`110` pairs) cause case-sensitive Python (`3,922`) and case-insensitive BI engines (`3,812`) to differ on distinct product codes.
