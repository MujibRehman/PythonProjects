# World Population Analysis

This project analyzes population data with Pandas and NumPy, then visualizes the results with Matplotlib.

## Features

- Loads country population data from CSV
- Cleans and sorts yearly records
- Calculates population growth rates
- Summarizes latest population by country
- Aggregates continent-wise population totals
- Exports processed results to CSV
- Displays population and growth charts

## Files

- `analysis.py` - main analysis workflow
- `visualizations.py` - plotting functions
- `requirements.txt` - project dependencies
- `data/population.csv` - input dataset
- `population_with_growth.csv` - generated processed output
- `continent_population.csv` - generated continent summary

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

The script prints analysis summaries, exports CSV files, and opens Matplotlib charts for visual inspection.
