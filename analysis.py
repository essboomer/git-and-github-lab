import pandas as pd

df = pd.read_csv("sales.csv")
print("N rows", len(df))
print("Mean sale", df["amount"].mean())
print("largest sale", df["amount"].max())
