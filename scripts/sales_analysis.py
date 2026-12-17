
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUTPUT = Path("data/processed")
OUTPUT.mkdir(parents=True, exist_ok=True)

customers = pd.read_csv(RAW / "customers.csv")
products = pd.read_csv(RAW / "products.csv")
orders = pd.read_csv(RAW / "orders.csv")

customers = customers.drop_duplicates(subset=["customer_id"])
products = products.drop_duplicates(subset=["product_id"])
orders = orders.drop_duplicates(subset=["order_id"])

sales = orders.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

sales = sales.merge(
    products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

sales["revenue"] = sales["quantity"] * sales["unit_price"]

sales.to_csv(OUTPUT / "enriched_sales.csv", index=False)

product_sales = sales.groupby(
    ["product_id", "product_name", "category"],
    as_index=False
).agg(
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum")
)

product_sales.to_csv(OUTPUT / "product_sales.csv", index=False)

customer_sales = sales.groupby(
    ["customer_id", "name", "city"],
    as_index=False
).agg(
    total_orders=("order_id", "nunique"),
    total_revenue=("revenue", "sum")
)

customer_sales.to_csv(OUTPUT / "customer_sales.csv", index=False)

print("\nSALES ANALYSIS COMPLETED")
print("Total orders:", len(sales))
print("Total revenue:", sales["revenue"].sum())

print("\nPRODUCT-WISE SALES")
print(product_sales.to_string(index=False))

print("\nCUSTOMER-WISE SALES")
print(customer_sales.to_string(index=False))

print("\nThree reports saved in data/processed/")
