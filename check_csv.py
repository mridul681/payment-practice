import pandas as pd

df = pd.read_csv("payments.csv")

print(df.head())
print(df.columns.tolist())
print(len(df))