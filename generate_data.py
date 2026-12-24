import pandas as pd
import random

users = {
    1: "Rahul",
    2: "Priya",
    3: "Aman",
    4: "Neha",
    5: "Rohit"
}

data = []

for i in range(1, 1001):

    user_id = random.randint(1, 5)

    name = users[user_id]

    amount = random.randint(100, 10000)

    day = random.randint(1, 31)

    date = "2026-12-" + str(day).zfill(2)

    data.append([user_id, name, amount, date])

df = pd.DataFrame(data, columns=[
    "user_id", "name", "amount", "payment_date"
])

df.to_csv("payments.csv", index=False)

print(df.head())
print("Total rows:", len(df))
