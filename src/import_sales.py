import pandas as pd
import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL password: ")

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=password,
    database="ecommerce_analytics"
)

cursor = connection.cursor()

try:
    cursor.execute("SELECT COUNT(*) FROM sales")
    existing_rows = cursor.fetchone()[0]

    if existing_rows > 0:
        print("Sales table already contains data. Import skipped.")

    else:
        query = """
        INSERT INTO sales (
            InvoiceNo, StockCode, Description,
            Quantity, InvoiceDate, UnitPrice,
            CustomerID, Country, TotalAmount,
            Year, Month, MonthName, YearMonth,
            Day, DayOfWeek, Hour, Quarter
        )
        VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
        """

        total_imported = 0

        for chunk in pd.read_csv(
            "data/processed/cleaned_sales.csv",
            chunksize=5000,
            dtype={
                "InvoiceNo": str,
                "StockCode": str,
                "CustomerID": "Int64"
            }
        ):
            chunk = chunk.astype(object).where(
                pd.notna(chunk), None
            )

            records = list(
                chunk.itertuples(index=False, name=None)
            )

            cursor.executemany(query, records)

            total_imported += len(records)

            print(f"Imported: {total_imported:,} records")

        assert total_imported == 524878

        connection.commit()

        print("\nSales Data Imported Successfully!")
        print(f"Total Records: {total_imported:,}")

except Exception as error:
    connection.rollback()
    print("Import Failed:", error)

finally:
    cursor.close()
    connection.close()