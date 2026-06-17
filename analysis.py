
import sqlite3
import pandas as pd


DATABASE = "sales.db"


def get_data(query):
    conn = sqlite3.connect(DATABASE)
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def total_sales():
    query = """
    SELECT SUM(sales) AS total_sales
    FROM sales
    """
    return get_data(query)


def top_products():
    query = """
    SELECT 
        product,
        SUM(sales) AS revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC
    """
    return get_data(query)


def region_performance():
    query = """
    SELECT 
        region,
        SUM(sales) AS revenue
    FROM sales
    GROUP BY region
    ORDER BY revenue DESC
    """
    return get_data(query)


def sales_summary():
    query = """
    SELECT *
    FROM sales
    """
    df = get_data(query)

    summary = {
        "Total Orders": len(df),
        "Total Revenue": df["sales"].sum(),
        "Average Sale": df["sales"].mean(),
        "Maximum Sale": df["sales"].max(),
        "Minimum Sale": df["sales"].min()
    }

    return summary