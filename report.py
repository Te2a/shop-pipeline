import sqlite3
import pandas as pd

conn = sqlite3.connect("shop.db")
products = pd.read_sql("SELECT * FROM products", conn)
orders = pd.read_sql("SELECT * FROM orders", conn)
customers = pd.read_sql("SELECT id, name, city FROM customers", conn)

df = orders.merge(products, left_on="product_id", right_on="id",
                    suffixes=("_orders", "_products"))

df["total"] = df["price"] * df["quantity"]

df = df.merge(customers, left_on="customer_id", right_on="id")

print(df.head())

summary = df.groupby(["category", "currency"])["total"].sum().reset_index()
pivot = summary.pivot_table(index="category", columns="currency", values="total", aggfunc="sum").reset_index()


with pd.ExcelWriter("report.xlsx") as writer:
    df.to_excel(writer, sheet_name="All", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
    pivot.to_excel(writer, sheet_name="Pivot", index=False)
