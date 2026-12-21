# Power BI Report — Polished Burgundy & Ivory Theme (`Ecommerce_Analytics.pbip`)

## Updates Applied (2026-12-21 Final Polish)
- **Fixed Blue Theme Fallback:** Added required `"selector": {"id": "default"}` entries on all `shape` & `actionButton` visuals, cleaned `burgundy_ivory_theme.json`, and applied explicit Burgundy/Wine Rose/Muted Rose/Gold/Sage/Terracotta colours directly on every visual (`0` blue hex codes remain).
- **Navigation Sidebar:** Deep burgundy `#651D32` with muted gold `#B89562` accent strip, **`E-COMMERCE ANALYTICS`** title, clean ivory active button, ivory text on inactive buttons, removed stray grey borders/rectangles.
- **Unclipped Headers & Dropdown Slicers:** Increased header heights (`40px` title + `24px` subtitle) and dropdown slicer heights (`60px`), removed technical axis titles (`showAxisTitle: false` on all 11 bar/column/line charts).
- **Exact Count KPIs:** Set `labelDisplayUnits: 1` on all count KPIs (`19,960`, `4,338`, `3,812`, `5,572,420`, `£533.17`, `38`, `2,845`, `1,493`, `524,878`) and `1,000,000` on `Gross Sales Revenue` (`£10.64M`). Removed heavy card shadows in favour of crisp `#E8DDD9` borders.
- **Partial Dec 2011 Note:** Added on Executive Overview subtitle, chart title, and sidebar footer.
- **Blank Customer Exclusion:** Applied `DimCustomer[CustomerID] IS NOT NULL` (`flt_known_cust_only`) + `Known Customer Revenue` on Customer Intelligence tables, RFM bar chart, Repeat donut, and Spend Tier chart so `(Blank)` (`£1,754,901.91`) is excluded from known-customer rankings.
- **Product Code Normalization & Renaming Fix:** Preserved raw `FactSales[StockCode]`, added `FactSales[StockCodeNorm]` (`3,812` normalized SKUs), and updated `DimProduct` to choose the **most frequent `Description`** per SKU (`22197` → `POPCORN HOLDER`, `56,898` units combined). Added `StockCodeNorm` to product chart tooltips.
- **Shopping Behavior Upgrades:** Added 7-row `DimWeekday` table (Mon–Sun incl. **Saturday = `0` orders** via `COALESCE([Total Orders], 0)`), added **dynamic `Peak Shopping Day` & `Peak Shopping Hour` DAX measures**, and applied a **3-color conditional background scale (`#F8F5EF` → `#D9A5B3` → `#651D32`)** to the Day × Hour heatmap matrix!
- **Pre-Polish Backup:** `D:\Ecommerce-Analytics\backups\pre_polish_backup_20261221\powerbi\`

## Manual Verification Steps in Power BI Desktop
1. Close any previously open instance of Power BI Desktop (without saving over the updated files).
2. Double-click **`D:\Ecommerce-Analytics\powerbi\Ecommerce_Analytics.pbip`**.
3. Click **Refresh** on the Home ribbon so `FactSales`, `DimProduct` (`StockCodeNorm`), `DimWeekday`, and `_Measures` load cleanly.
4. Inspect all 4 pages:
   - Verify deep burgundy `#651D32` sidebar, ivory canvas `#F8F5EF`, zero blue visuals.
   - Verify Page 1 KPIs (`£10.64M`, `19,960`, `4,338`, `3,812`, `5,572,420`, `£533.17`, `38`).
   - Verify Page 2 tables exclude `(Blank)` customer (`Known Customer Revenue` total = `£8,887,208.89`).
   - Verify Page 3 shows `POPCORN HOLDER` (`56,898` units) on Quantity chart and tooltip shows `StockCodeNorm`.
   - Verify Page 4 shows Monday–Sunday (Saturday = `0`), conditional Burgundy–Rose–Ivory heatmap, and dynamic Peak Day (`Thursday`) & Peak Hour (`12:00`).
   - Test `Ctrl + Click` navigation buttons and slicers.
5. Save as **`D:\Ecommerce-Analytics\reports\Ecommerce_Analytics.pbix`**.
6. Capture genuine screenshots of all 4 pages into `reports/screenshots/`:
   - `powerbi_executive_overview.png`
   - `powerbi_customer_intelligence.png`
   - `powerbi_product_market.png`
   - `powerbi_shopping_behavior.png`
