import pandas as pd
import numpy as np

print("Libraries imported successfully!")
df = pd.read_excel("data/Online Retail.xlsx")

print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
df.info()
print("\n--- DATA QUALITY ASSESSMENT ---")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nNegative Quantity:")
print((df["Quantity"] < 0).sum())

print("\nZero Quantity:")
print((df["Quantity"] == 0).sum())

print("\nInvalid Unit Price:")
print((df["UnitPrice"] <= 0).sum())

print("\nCancelled Orders:")
print(df["InvoiceNo"].astype(str).str.startswith("C").sum())

print("\n--- DATA CLEANING ---")

original_rows = len(df)

df = df.drop_duplicates().copy()

print("Original Records:", original_rows)
print("Records After Removing Duplicates:", len(df))
print("Duplicates Removed:", original_rows - len(df))
df["Description"] = df["Description"].fillna("Unknown Product")

print("\nMissing Descriptions After Cleaning:")
print(df["Description"].isnull().sum())
df["InvoiceNo"] = df["InvoiceNo"].astype("string")
df["StockCode"] = df["StockCode"].astype("string")
df["CustomerID"] = df["CustomerID"].astype("Int64")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nUpdated Data Types:")
print(df.dtypes)
cancelled = df["InvoiceNo"].str.startswith("C")
negative_quantity = df["Quantity"] < 0

returns = df[cancelled | negative_quantity].copy()

print("\nCancellation and Return Records:", len(returns))
invalid = df[
    ~(cancelled | negative_quantity) &
    ((df["Quantity"] <= 0) | (df["UnitPrice"] <= 0))
].copy()

print("Invalid Transaction Records:", len(invalid))
sales = df[
    ~cancelled &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

print("Valid Sales Records:", len(sales))
customers = sales[sales["CustomerID"].notna()].copy()

print("Customer Analysis Records:", len(customers))
print("\n--- CLEANING VALIDATION ---")

print("Total Records:", len(df))
print("Valid Sales:", len(sales))
print("Returns and Cancellations:", len(returns))
print("Invalid Transactions:", len(invalid))

assert len(df) == len(sales) + len(returns) + len(invalid)

print("Record Count Validation Successful!")
print("\n--- FEATURE ENGINEERING ---")

sales["TotalAmount"] = sales["Quantity"] * sales["UnitPrice"]
sales["Year"] = sales["InvoiceDate"].dt.year
sales["Month"] = sales["InvoiceDate"].dt.month
sales["MonthName"] = sales["InvoiceDate"].dt.month_name()
sales["YearMonth"] = sales["InvoiceDate"].dt.strftime("%Y-%m")
sales["Day"] = sales["InvoiceDate"].dt.day
sales["DayOfWeek"] = sales["InvoiceDate"].dt.day_name()
sales["Hour"] = sales["InvoiceDate"].dt.hour
sales["Quarter"] = sales["InvoiceDate"].dt.quarter
customers = sales[sales["CustomerID"].notna()].copy()

returns["TotalAmount"] = returns["Quantity"] * returns["UnitPrice"]
print("\nNew Dataset Shape:")
print(sales.shape)

print("\nUpdated Columns:")
print(sales.columns.tolist())

print("\nFeature Engineering Preview:")
print(sales[["InvoiceDate", "TotalAmount", "MonthName",
             "DayOfWeek", "Hour", "Quarter"]].head())

print("\nTotal Sales Revenue (£):")
print(round(sales["TotalAmount"].sum(), 2))
import os

os.makedirs("data/processed", exist_ok=True)
sales.to_csv("data/processed/cleaned_sales.csv", index=False)

customers.to_csv("data/processed/customer_transactions.csv", index=False)

returns.to_csv("data/processed/returns.csv", index=False)

invalid.to_csv("data/processed/invalid_transactions.csv", index=False)

print("\n--- DATA EXPORT COMPLETED ---")
print("All four datasets saved successfully!")
print("\n--- FINAL DATA VALIDATION ---")

assert sales["Quantity"].gt(0).all()
assert sales["UnitPrice"].gt(0).all()
assert not sales["InvoiceNo"].str.startswith("C").any()
assert customers["CustomerID"].notna().all()
assert sales["Description"].notna().all()
assert sales.shape[1] == 17

print("All validation checks passed!")

print("\nValid Sales Records:", len(sales))
print("Customer Records:", len(customers))
print("Return and Cancellation Records:", len(returns))
print("Invalid Records:", len(invalid))

print("\nData Cleaning Completed Successfully!")