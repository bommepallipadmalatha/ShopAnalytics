
from pathlib import Path
import pandas as pd

from backend.database import engine

RAW = Path("data/raw")
OUTPUT = Path("data/processed")

OUTPUT.mkdir(parents=True, exist_ok=True)


def process_and_load_sales():

    # Read the three uploaded files
    customers = pd.read_csv(RAW / "customers.csv")
    products = pd.read_csv(RAW / "products.csv")
    orders = pd.read_csv(RAW / "orders.csv")

    # Remove duplicate records
    customers = customers.drop_duplicates(subset=["customer_id"])
    products = products.drop_duplicates(subset=["product_id"])
    orders = orders.drop_duplicates(subset=["order_id"])

    # Join orders with customer details
    sales = orders.merge(
        customers,
        on="customer_id",
        how="left",
        validate="many_to_one"
    )

    # Join sales with product details
    sales = sales.merge(
        products,
        on="product_id",
        how="left",
        validate="many_to_one"
    )

    # Calculate revenue
    sales["revenue"] = sales["quantity"] * sales["unit_price"]

    # Save processed report
    sales.to_csv(OUTPUT / "enriched_sales.csv", index=False)

    # Generate product report
    product_sales = sales.groupby(
        ["product_id", "product_name", "category"],
        as_index=False
    ).agg(
        total_quantity=("quantity", "sum"),
        total_revenue=("revenue", "sum")
    )

    product_sales.to_csv(
        OUTPUT / "product_sales.csv",
        index=False
    )

    # Generate customer report
    customer_sales = sales.groupby(
        ["customer_id", "name", "city"],
        as_index=False
    ).agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("revenue", "sum")
    )

    customer_sales.to_csv(
        OUTPUT / "customer_sales.csv",
        index=False
    )

    # Replace old sales records safely
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "DELETE FROM sales_analysis"
        )

        sales.to_sql(
            name="sales_analysis",
            con=connection,
            if_exists="append",
            index=False
        )

    return {
        "message": "Processing and MySQL storage successful",
        "total_orders": len(sales),
        "total_revenue": float(sales["revenue"].sum())
    }
