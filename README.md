# Python Projects

A collection of Python data analysis projects using core Python, NumPy, Pandas, and Matplotlib.

## Projects

### [EcommerceDataAnalysis](/Users/mujiburrehman/Documents/PythonProject/EcommerceDataAnalysis)
Analyzes order data to calculate total revenue, category performance, customer revenue, and monthly sales trends.

### [NumpySalesAnalysis](/Users/mujiburrehman/Documents/PythonProject/NumpySalesAnalysis)
Uses NumPy arrays to calculate product sales totals, monthly averages, growth percentages, outlier detection, and a small performance benchmark.

### [StudentPerformanceAnalysis](/Users/mujiburrehman/Documents/PythonProject/StudentPerformanceAnalysis)
Reads student score data from CSV and generates a simple performance report with averages, grades, top performer, and lowest performer.

### [WorldPopulationAnalysis](/Users/mujiburrehman/Documents/PythonProject/WorldPopulationAnalysis)
Processes world population data, calculates country growth rates, summarizes continent populations, and generates charts with Matplotlib.

## Repository Structure

```text
PythonProject/
├── EcommerceDataAnalysis/
├── NumpySalesAnalysis/
├── StudentPerformanceAnalysis/
├── WorldPopulationAnalysis/
└── README.md
```

## Getting Started

1. Create and activate a virtual environment.
2. Install dependencies for the project you want to run.
3. Run the target script from inside that project folder.

Example:

```bash
cd EcommerceDataAnalysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
```

## Notes

- Each project is self-contained and has its own README.
- Virtual environments and Python cache files are ignored through `.gitignore`.
- Some projects generate CSV outputs when the scripts are run.