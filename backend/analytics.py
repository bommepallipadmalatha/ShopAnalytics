
from sqlalchemy import text
from backend.database import engine


def get_sales_summary():
    query = text("""
        SELECT
            COUNT(*) AS total_orders,
            SUM(quantity * unit_price) AS total_revenue,
            SUM(quantity) AS total_quantity
        FROM sales_analysis
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().first()

    return dict(result)


def get_product_sales():
    query = text("""
        SELECT
            product_name,
            SUM(quantity) AS total_quantity,
            SUM(revenue) AS total_revenue
        FROM sales_analysis
        GROUP BY product_name
        ORDER BY total_revenue DESC
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().all()

    return [dict(row) for row in result]


def get_customer_sales():
    query = text("""
        SELECT
            name,
            city,
            SUM(revenue) AS total_revenue
        FROM sales_analysis
        GROUP BY customer_id, name, city
        ORDER BY total_revenue DESC
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().all()

    return [dict(row) for row in result]
