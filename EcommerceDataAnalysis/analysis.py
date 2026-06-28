import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "orders.csv"


def load_data(file_path):
    """
    Load CSV data into a Pandas DataFrame.
    """
    df = pd.read_csv(file_path)
    return df


def clean_data(df):
    """
    Clean and prepare data for analysis.
    """
    # Convert order_date to datetime
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Handle missing prices by filling with 0
    df["price"] = df["price"].fillna(0)

    # Create total_amount column
    df["total_amount"] = df["price"] * df["quantity"]

    return df


def analyze_sales(df):
    """
    Perform sales analysis.
    """
    print("\n📊 E-Commerce Sales Analysis\n")

    # Total revenue
    total_revenue = df["total_amount"].sum()
    print(f"💰 Total Revenue: {total_revenue}")

    # Revenue by category
    revenue_by_category = (
        df.groupby("category")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n📦 Revenue by Category:")
    print(revenue_by_category)

    # Top customers
    top_customers = (
        df.groupby("customer")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n👤 Top Customers:")
    print(top_customers)

    # Monthly sales trend
    df["month"] = df["order_date"].dt.to_period("M")
    monthly_sales = df.groupby("month")["total_amount"].sum()

    print("\n📅 Monthly Sales Trend:")
    print(monthly_sales)

    return revenue_by_category, top_customers, monthly_sales


def export_reports(category_sales, customer_sales, monthly_sales):
    """
    Export analysis results to CSV files.
    """
    category_sales.to_csv(BASE_DIR / "revenue_by_category.csv")
    customer_sales.to_csv(BASE_DIR / "revenue_by_customer.csv")
    monthly_sales.to_csv(BASE_DIR / "monthly_sales.csv")


def main():
    df = load_data(DATA_FILE)
    df = clean_data(df)

    category_sales, customer_sales, monthly_sales = analyze_sales(df)
    export_reports(category_sales, customer_sales, monthly_sales)

    print("\n✅ Reports exported successfully.")


if __name__ == "__main__":
    main()
