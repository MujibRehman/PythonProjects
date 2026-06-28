# Ecommerce Data Analysis

This project analyzes e-commerce order data using Pandas and exports summary reports as CSV files.

## Features

- Loads order data from `data/orders.csv`
- Cleans order dates and missing prices
- Calculates total revenue
- Groups revenue by category
- Finds top customers by revenue
- Summarizes monthly sales trends
- Exports reports to CSV

## Files

- `analysis.py` - main analysis script
- `requirements.txt` - project dependencies
- `data/orders.csv` - input dataset
- `revenue_by_category.csv` - generated category summary
- `revenue_by_customer.csv` - generated customer summary
- `monthly_sales.csv` - generated monthly sales summary

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python analysis.py
```

## Output

The script prints analysis results to the terminal and exports summary CSV files into the project folder.
