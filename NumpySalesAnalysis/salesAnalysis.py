import numpy as np

# Monthly sales data for 3 products over 6 months
# Rows = Months, Columns = Products
sales_data = np.array([
    [1200, 1500, 5000],
    [1300, 1600, 1750],
    [1250, 1580, 1900],
    [1400, 1650, 2000],
    [1500, 1700, 2100],
    [1600, 1800, 2200]
])


def total_sales_per_product(data):
    """
    Calculate total sales for each product.
    """
    return np.sum(data, axis=0)


def average_monthly_sales(data):
    """
    Calculate average monthly sales per product.
    """
    return np.mean(data, axis=0)


def monthly_growth_percentage(data):
    """
    Calculate month-over-month growth percentage.
    """
    growth = (data[1:] - data[:-1]) / data[:-1] * 100
    return np.round(growth, 2)


def detect_outliers(data):
    """
    Detect months where sales deviate significantly.
    """
    mean = np.mean(data, axis=0)
    std = np.std(data, axis=0)

    upper_bound = mean + 2 * std
    lower_bound = mean - 2 * std

    return (data > upper_bound) | (data < lower_bound)


def main():
    print("\n📊 Sales Data Analysis (NumPy)\n")

    total_sales = total_sales_per_product(sales_data)
    avg_sales = average_monthly_sales(sales_data)
    growth = monthly_growth_percentage(sales_data)
    outliers = detect_outliers(sales_data)

    print("Total Sales Per Product:", total_sales)
    print("Average Monthly Sales:", np.round(avg_sales, 2))

    print("\n📈 Month-over-Month Growth (%):")
    print(growth)

    print("\n⚠️ Outlier Detection (True = Outlier):")
    print(outliers)


if __name__ == "__main__":
    main()
