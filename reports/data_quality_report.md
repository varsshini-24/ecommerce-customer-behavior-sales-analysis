# Data Quality Report — E-Commerce Customer Behavior & Sales Analysis

**Source Dataset:** UCI Online Retail Dataset (`data/Online Retail.xlsx`)  
**Reporting Period:** December 1, 2010 – December 9, 2011  
**Cleaning Pipeline:** [`src/data_cleaning.py`](../src/data_cleaning.py)  
**Validation Date:** 2026-12-21

---

## 1. Original Dataset Overview

| Metric | Value |
| --- | ---: |
| Raw file | `data/Online Retail.xlsx` (23.16 MB) |
| Total raw records | **541,909** |
| Total raw columns | **8** |
| Date range (min) | `2010-12-01 08:26:00` |
| Date range (max) | `2011-12-09 12:50:00` |

> **Note:** Both December 2010 (starts Dec 1) and especially December 2011 (ends Dec 9, 2011 — only 9 days) are affected by boundary/partial-month coverage.

---

## 2. Missing Value Analysis (Raw Dataset)

| Column | Missing Count | Missing % | Handling Strategy |
| --- | ---: | ---: | --- |
| `InvoiceNo` | 0 | 0.00% | Converted to string |
| `StockCode` | 0 | 0.00% | Converted to string |
| `Description` | **1,454** | 0.27% | Imputed as `"Unknown Product"` (`0` missing after cleaning) |
| `Quantity` | 0 | 0.00% | Retained as integer; filtered `> 0` for valid sales |
| `InvoiceDate` | 0 | 0.00% | Parsed as `datetime64[ns]` |
| `UnitPrice` | 0 | 0.00% | Retained as float; filtered `> 0` for valid sales |
| `CustomerID` | **135,080** | 24.93% | Retained as nullable `Int64` in `cleaned_sales.csv`; **excluded** from `customer_transactions.csv` & RFM |
| `Country` | 0 | 0.00% | Retained as string |

In the final valid sales dataset (`524,878` rows):
- **`132,186` rows (25.18%)** have a missing `CustomerID`, representing **`£1,754,901.91` (16.49%)** of gross sales revenue.
- **`0` rows** remain with `"Unknown Product"` in valid sales (all missing descriptions occurred in returns/invalid records).

---

## 3. Duplicate, Cancellation & Invalid Transaction Analysis

| Condition (Raw / Post-Dedup) | Count | Notes |
| --- | ---: | --- |
| Exact duplicate rows (raw) | **5,268** | Removed via `df.drop_duplicates()` |
| Cancelled invoices (`InvoiceNo` starts with `'C'`, raw) | **9,288** | Separated into `returns.csv` |
| Negative quantity rows (`Quantity < 0`, raw) | **10,624** | Includes cancellations & inventory adjustments |
| Zero quantity rows (`Quantity == 0`, raw) | **0** | None present |
| Non-positive unit price (`UnitPrice <= 0`, raw) | **2,517** | Includes bad debt / freebies / adjustments |
| Cancellations & negative quantity (post-dedup) | **10,587** | Exported to `data/processed/returns.csv` (`TotalAmount = -£893,979.73`) |
| Invalid transactions (`UnitPrice <= 0` or `Quantity <= 0`, non-return, post-dedup) | **1,176** | Exported to `data/processed/invalid_transactions.csv` |

---

## 4. Record Reconciliation

| Stage | Record Count | Formula / Status |
| --- | ---: | --- |
| Original raw records | **541,909** | Input |
| − Exact duplicate records removed | **−5,268** | `df.drop_duplicates()` |
| **= Records after duplicate removal** | **536,641** | Verified |
| − Cancellations & negative-quantity records | **−10,587** | Saved to `returns.csv` |
| − Invalid transactions (`Quantity <= 0` or `UnitPrice <= 0`) | **−1,176** | Saved to `invalid_transactions.csv` |
| **= Valid sales records** | **524,878** | Saved to `cleaned_sales.csv` |
| Check: `524,878 + 10,587 + 1,176` | **536,641** | **PASS (exact match)** |
| Subset: Customer analysis records (`CustomerID IS NOT NULL`) | **392,692** | Saved to `customer_transactions.csv` |
| Subset: Unique known customers (RFM table) | **4,338** | Saved to `rfm_customers.csv` |

---

## 5. Non-Standard Product Codes Check

Applying the provisional regex filter `^[0-9]{5}[A-Za-z]*$` used in `src/eda.py` and `sql/advanced_analysis.sql` splits valid sales into:
- **Standard product rows:** `522,504` rows across `3,900` distinct `StockCode`s.
- **Non-product / special transaction code rows:** `2,374` rows (`£395,289.93`), comprising codes: `AMAZONFEE`, `B`, `BANK CHARGES`, `C2`, `DCGS0003`, `DCGS0004`, `DCGS0069`, `DCGS0070`, `DCGS0076`, `DCGSSBOY`, `DCGSSGIRL`, `DOT`, `M`, `PADS`, `POST`, `S`, `gift_0001_10`–`gift_0001_50`, and `m`.

Headline KPIs (`Gross Sales Revenue`, `Total Orders`, `Distinct Product Codes = 3,922`, `Total Quantity Sold = 5,572,420`) intentionally retain all valid sales rows to preserve consistency across Python, MySQL, Excel, and Power BI, while **product rankings** apply the provisional regex filter.

---

## 6. Automated Data Quality Checks (`assert` & Validation)

- `Quantity > 0` for all valid sales rows — **PASS**
- `UnitPrice > 0` for all valid sales rows — **PASS**
- No `InvoiceNo` starting with `'C'` in valid sales — **PASS**
- No NULL `CustomerID` in `customer_transactions.csv` — **PASS**
- No NULL `Description` in `cleaned_sales.csv` — **PASS**
- Column count = `17` in `cleaned_sales.csv` — **PASS**
- Exact reconciliation `len(dedup) == len(sales) + len(returns) + len(invalid)` — **PASS**
- `len(rfm_customers) == 4,338` known customers — **PASS**

---

## 7. Methodological Limitations

1. **Gross vs. Net Revenue:** `Gross Sales Revenue (£10,642,110.80)` excludes `returns.csv` (`-£893,979.73`) and is not net revenue.
2. **Missing Customer IDs:** Customer-level metrics (`4,338` customers, `65.58%` repeat rate, RFM) exclude `132,186` anonymous/guest sales rows (`16.49%` of revenue).
3. **Exact Duplicate Removal:** Dropping exact duplicates may inadvertently remove legitimate identical line items recorded within the same minute on an invoice.
4. **Provisional Product-Code Filtering:** Regex `^[0-9]{5}[A-Za-z]*$` removes known fees/postage codes for product rankings but still retains edge-case codes in headline KPIs (`3,922` distinct codes).
5. **Description-Based Grouping:** Grouping products by `Description` rather than `StockCode` can split renamed variants of the same SKU or merge distinct codes with identical descriptions.
6. **Cancellation / Adjustment Ambiguity:** `returns.csv` mixes customer cancellations (`C*` invoices) with negative-quantity manual/inventory adjustments.
7. **Partial Month Effect:** December 2011 ends on December 9, 2011, depressing its monthly total compared to full months.
8. **Historical Dataset:** Data covers Dec 2010 – Dec 2011 and does not reflect current e-commerce market conditions.
