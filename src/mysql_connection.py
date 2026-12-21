import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL password: ")

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="ecommerce_analytics"
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")

        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")

        print("Connected Database:", cursor.fetchone()[0])

        cursor.close()
        connection.close()

        print("Connection Closed Successfully!")

except mysql.connector.Error as error:
    print("Connection Failed:", error)