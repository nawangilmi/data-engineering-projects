# Video Game Sales Analyzer

A simple Python command-line tool that reads a CSV file containing video game sales data and calculates total sales for a selected region.

This project is part of **Week 1: Python & CSV Foundations** in a Data Engineering roadmap project by me.

---

## Features

- Reads CSV data using Python's built-in `csv` module
- Supports UTF-8 encoded files
- Allows limiting the number of rows processed
- Lets the user choose which sales column to aggregate
- Handles empty datasets safely

---

## Dataset

Dataset is from https://www.kaggle.com/datasets/zahidmughal2343/video-games-sale

The script expects a CSV file with columns like:
- `EU_Sales`
- `NA_Sales`
- `JP_Sales`
- `Global_Sales`

Example file path used in the script:
`data/week-1/video games sales.csv`


---

## Requirements

- Python python 3.11
- No external libraries required

---

## Usage

Run the script from the command line.

### Aggregate full dataset
python data_explorer.py --column EU_Sales

### Limit to 100 Rows
python data_explorer.py --limit 100 --column EU_Sales

