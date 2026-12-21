import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sales = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"InvoiceNo": "string", "StockCode": "string",
           "CustomerID": "Int64"},
    parse_dates=["InvoiceDate"]
)

customers = pd.read_csv(
    "data/processed/customer_transactions.csv",
    dtype={"InvoiceNo": "string", "StockCode": "string",
           "CustomerID": "Int64"},
    parse_dates=["InvoiceDate"]
)

print("Datasets loaded successfully!")

print("\nSales Dataset:", sales.shape)
print("Customer Dataset:", customers.shape)
print("\n--- BUSINESS KPI ANALYSIS ---")

total_revenue = sales["TotalAmount"].sum()

total_orders = sales["InvoiceNo"].nunique()

total_customers = customers["CustomerID"].nunique()

total_products = sales["StockCode"].nunique()

total_quantity = sales["Quantity"].sum()

average_order_value = total_revenue / total_orders

total_countries = sales["Country"].nunique()
print(f"Total Revenue: £{total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Products: {total_products:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Order Value: £{average_order_value:,.2f}")
print(f"Total Countries: {total_countries}")
print("\n--- MONTHLY REVENUE ANALYSIS ---")

monthly_revenue = sales.groupby("YearMonth")["TotalAmount"].sum()

print(monthly_revenue)
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="#2563EB",
    linewidth=2.5
)

plt.title("Monthly Sales Revenue Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.ticklabel_format(style="plain", axis="y")
plt.grid(alpha=0.3)
plt.tight_layout()
import os

os.makedirs("reports/figures", exist_ok=True)

plt.savefig(
    "reports/figures/monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print("\nHighest Revenue Month:", monthly_revenue.idxmax())
print(f"Highest Monthly Revenue: £{monthly_revenue.max():,.2f}")

print("Lowest Revenue Month:", monthly_revenue.idxmin())
print(f"Lowest Monthly Revenue: £{monthly_revenue.min():,.2f}")
print("\n--- COUNTRY-WISE REVENUE ANALYSIS ---")

country_revenue = sales.groupby("Country")["TotalAmount"].sum()

top_countries = country_revenue.sort_values(
    ascending=False
).head(10)

print(top_countries)
plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index,
    color="#2563EB"
)

plt.title("Top 10 Countries by Sales Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.ticklabel_format(style="plain", axis="x")
plt.grid(axis="x", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "reports/figures/country_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
top_country = country_revenue.idxmax()

country_share = (
    country_revenue.max() / total_revenue
) * 100

print("\nHighest Revenue Country:", top_country)
print(f"Revenue Contribution: {country_share:.2f}%")
print("\n--- PRODUCT ANALYSIS ---")

products = sales[
    sales["StockCode"].str.match(r"^\d{5}[A-Za-z]*$")
].copy()
product_revenue = products.groupby(
    "Description"
)["TotalAmount"].sum()

top_products = product_revenue.nlargest(10)

print("\nTop 10 Products by Revenue:")
print(top_products)
plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index,
    color="#2563EB"
)

plt.title("Top 10 Products by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig(
    "reports/figures/top_products_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
top_quantity = products.groupby(
    "Description"
)["Quantity"].sum().nlargest(10)

print("\nTop 10 Products by Quantity Sold:")
print(top_quantity)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_quantity.values,
    y=top_quantity.index,
    color="#0D9488"
)

plt.title("Top 10 Products by Quantity Sold", fontsize=16)
plt.xlabel("Units Sold")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig(
    "reports/figures/top_products_quantity.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print("\n--- CUSTOMER SPENDING ANALYSIS ---")

customer_spending = customers.groupby(
    "CustomerID"
)["TotalAmount"].sum()

print("\nCustomer Spending Statistics:")
print(customer_spending.describe())
top_customers = customer_spending.nlargest(10)

print("\nTop 10 Customers by Spending:")
print(top_customers)

print(f"\nAverage Customer Spending: £{customer_spending.mean():,.2f}")
print(f"Median Customer Spending: £{customer_spending.median():,.2f}")
print(f"Highest Customer Spending: £{customer_spending.max():,.2f}")
plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_customers.values,
    y=top_customers.index.astype(str),
    color="#7C3AED"
)

plt.title("Top 10 Customers by Spending", fontsize=16)
plt.xlabel("Total Spending (£)")
plt.ylabel("Customer ID")
plt.tight_layout()

plt.savefig(
    "reports/figures/top_customers.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
plt.figure(figsize=(12, 6))

sns.histplot(
    customer_spending,
    bins=50,
    log_scale=True,
    color="#0D9488"
)

plt.title("Customer Spending Distribution", fontsize=16)
plt.xlabel("Total Spending (£) - Log Scale")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "reports/figures/customer_spending_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print("\n--- SHOPPING PATTERN ANALYSIS ---")

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

daily_orders = sales.groupby(
    "DayOfWeek"
)["InvoiceNo"].nunique().reindex(day_order, fill_value=0)

print("\nOrders by Day:")
print(daily_orders)

print("\nPeak Shopping Day:", daily_orders.idxmax())
plt.figure(figsize=(10, 6))

sns.barplot(
    x=daily_orders.index,
    y=daily_orders.values,
    color="#2563EB"
)

plt.title("Shopping Orders by Day of Week", fontsize=16)
plt.xlabel("Day")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    "reports/figures/shopping_days.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
hourly_orders = sales.groupby(
    "Hour"
)["InvoiceNo"].nunique().reindex(range(24), fill_value=0)

print("\nOrders by Hour:")
print(hourly_orders)

print("\nPeak Shopping Hour:", hourly_orders.idxmax())
plt.figure(figsize=(12, 6))

plt.plot(
    hourly_orders.index,
    hourly_orders.values,
    marker="o",
    color="#0D9488",
    linewidth=2.5
)

plt.title("Shopping Orders by Hour", fontsize=16)
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Orders")
plt.xticks(range(24))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "reports/figures/shopping_hours.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print("\n--- REPEAT CUSTOMER ANALYSIS ---")

customer_orders = customers.groupby(
    "CustomerID"
)["InvoiceNo"].nunique()

one_time_customers = (customer_orders == 1).sum()

repeat_customers = (customer_orders > 1).sum()

repeat_customer_rate = (
    repeat_customers / total_customers
) * 100
print(f"Total Customers: {total_customers:,}")
print(f"One-Time Customers: {one_time_customers:,}")
print(f"Repeat Customers: {repeat_customers:,}")
print(f"Repeat Customer Rate: {repeat_customer_rate:.2f}%")

print(f"Average Orders per Customer: {customer_orders.mean():.2f}")
plt.figure(figsize=(8, 8))

plt.pie(
    [one_time_customers, repeat_customers],
    labels=["One-Time Customers", "Repeat Customers"],
    colors=["#94A3B8", "#2563EB"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

plt.text(
    0, 0,
    f"{total_customers:,}\nCustomers",
    ha="center",
    va="center",
    fontsize=16,
    fontweight="bold"
)

plt.title("Customer Purchase Behaviour", fontsize=16)
plt.tight_layout()

plt.savefig(
    "reports/figures/repeat_customers.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print("\n--- RFM CUSTOMER SEGMENTATION ---")

reference_date = sales["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)

rfm = customers.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max().normalize()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("TotalAmount", "sum")
)

print("\nReference Date:", reference_date)

print("\nRFM Dataset:")
print(rfm.head(10))

print("\nRFM Statistics:")
print(rfm.describe())
rfm["R_Score"] = np.ceil(
    rfm["Recency"].rank(ascending=False, pct=True) * 5
).astype(int)

rfm["F_Score"] = np.ceil(
    rfm["Frequency"].rank(pct=True) * 5
).astype(int)

rfm["M_Score"] = np.ceil(
    rfm["Monetary"].rank(pct=True) * 5
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

print("\nRFM Scores:")
print(rfm.head(10))
def segment_customer(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "Champions"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 4:
        return "At Risk Customers"

    elif row["F_Score"] >= 4:
        return "Loyal Customers"

    elif row["R_Score"] >= 4 and row["Frequency"] == 1:
        return "New Customers"

    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Potential Loyalists"

    else:
        return "Other Customers"


rfm["Segment"] = rfm.apply(segment_customer, axis=1)

print("\nCustomer Segment Distribution:")
print(rfm["Segment"].value_counts())
segment_counts = rfm["Segment"].value_counts()

plt.figure(figsize=(12, 6))

sns.barplot(
    x=segment_counts.values,
    y=segment_counts.index,
    hue=segment_counts.index,
    palette="viridis",
    legend=False
)

plt.title("RFM Customer Segmentation", fontsize=16)
plt.xlabel("Number of Customers")
plt.ylabel("Customer Segment")
plt.tight_layout()

plt.savefig(
    "reports/figures/rfm_segmentation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
rfm.to_csv("data/processed/rfm_customers.csv")

assert len(rfm) == total_customers
assert rfm["Segment"].notna().all()

print("\nRFM Dataset Saved Successfully!")
print("RFM Customer Segmentation Completed!")
summary = f"""
# E-commerce Customer Behavior & Sales Analysis

## Key Performance Indicators

- Gross Sales Revenue: £{total_revenue:,.2f}
- Total Orders: {total_orders:,}
- Known Customers: {total_customers:,}
- Distinct Product Codes: {total_products:,}
- Total Quantity Sold: {total_quantity:,}
- Average Order Value: £{average_order_value:,.2f}
- Total Countries: {total_countries}

## Sales Insights

- Highest Revenue Month: {monthly_revenue.idxmax()}
- Highest Monthly Revenue: £{monthly_revenue.max():,.2f}
- Leading Country: {top_country}
- Country Revenue Contribution: {country_share:.2f}%
- Highest Revenue Product: {top_products.idxmax()}
- Most Sold Product: {top_quantity.idxmax()}

## Customer Behaviour

- Average Customer Spending: £{customer_spending.mean():,.2f}
- Median Customer Spending: £{customer_spending.median():,.2f}
- Peak Shopping Day: {daily_orders.idxmax()}
- Peak Shopping Hour: {hourly_orders.idxmax()}:00
- One-Time Customers: {one_time_customers:,}
- Repeat Customers: {repeat_customers:,}
- Repeat Customer Rate: {repeat_customer_rate:.2f}%

## RFM Customer Segmentation

{segment_counts.to_string()}

## Analysis Limitations

- Revenue represents gross sales, not net revenue.
- Customer analysis excludes missing Customer IDs.
- Exact duplicate records were removed.
- Product rankings use description-based grouping
  and provisional product-code filtering.
- Customer segments use custom RFM scoring rules.
- Partial months may affect monthly comparisons.
"""
with open(
    "reports/business_insights.md",
    "w",
    encoding="utf-8"
) as file:
    file.write(summary)

print("\n--- FINAL EDA SUMMARY ---")
print(summary)

print("\nBusiness Insights Report Saved!")
print("Exploratory Data Analysis Completed!")