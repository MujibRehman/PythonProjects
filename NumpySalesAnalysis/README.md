# NumPy Sales Analysis

This project uses NumPy to analyze monthly product sales and compare NumPy performance against a plain Python loop.

## Features

- Calculates total sales per product
- Calculates average monthly sales
- Computes month-over-month growth percentages
- Detects outliers using standard deviation
- Includes a small benchmark script

## Files

- `salesAnalysis.py` - main NumPy analysis script
- `benchmark.py` - simple performance comparison
- `requirements.txt` - project dependencies

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python salesAnalysis.py
python benchmark.py
```
