import pandas as pd
import mysql.connector
from getpass import getpass

df = pd.read_csv("payments.csv")

password = getpass("MySQL password: ")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="payment_practice_db"
)

cursor = conn.cursor()

sql = """
INSERT INTO payments (user_id, amount, payment_date)
VALUES (%s, %s, %s)
"""

for i, row in df.iterrows():

    values = (
        int(row["user_id"]),
        float(row["amount"]),
        row["payment_date"]
    )

    cursor.execute(sql, values)

conn.commit()

print("Data inserted successfully")

cursor.close()
conn.close()