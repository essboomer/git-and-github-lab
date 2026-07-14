import pandas as pd

df = pd.read_csv("sales.csv")
print("Number of rows", len(df))
print("Mean sale amount", df["amount"].mean())
print("largest sale amount", df["amount"].max())
