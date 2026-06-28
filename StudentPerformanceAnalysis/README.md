# Student Performance Analysis

This project reads student marks from a CSV file and generates a simple performance report using standard Python.

## Features

- Loads student data from `data/students.csv`
- Calculates average scores
- Assigns grades
- Identifies the top performer
- Identifies the student who needs improvement

## Files

- `analyzer.py` - main script
- `utils.py` - helper functions for averages and grading
- `requirements.txt` - project dependencies
- `data/students.csv` - input dataset

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python analyzer.py
```
