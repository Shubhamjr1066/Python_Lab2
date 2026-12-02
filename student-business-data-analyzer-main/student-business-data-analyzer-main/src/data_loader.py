"""
data_loader.py
--------------
Loads the two CSV datasets into Pandas DataFrames.

A DataFrame is like an Excel sheet inside Python:
it has rows (records) and columns (fields).
"""

import os

import pandas as pd

from src.utils import print_subtitle

# Build the path to the "data" folder.
# __file__ is this file's location -> go up one folder (src -> project root).
# This way the program works no matter where it is started from.
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_DIR, "data")

STUDENT_FILE = os.path.join(DATA_DIR, "students.csv")
BUSINESS_FILE = os.path.join(DATA_DIR, "business_sales.csv")


def load_students():
    """Read students.csv and return it as a DataFrame."""
    students = pd.read_csv(STUDENT_FILE)
    return students


def load_business():
    """
    Read business_sales.csv and return it as a DataFrame.
    Also adds two new columns:
      - revenue = quantity * unit_price
      - month   = month name taken from the date (e.g. 'January')
    """
    sales = pd.read_csv(BUSINESS_FILE)

    # Create a new column by multiplying two existing columns (row by row).
    sales["revenue"] = sales["quantity"] * sales["unit_price"]

    # Convert the text date into a real date, then take the month name.
    sales["date"] = pd.to_datetime(sales["date"])
    sales["month"] = sales["date"].dt.month_name()

    return sales


def show_dataset_info(df, name):
    """Print basic information about a DataFrame."""
    print_subtitle(f"{name} Dataset")
    print(f"Rows: {df.shape[0]}   Columns: {df.shape[1]}")
    print("Column names:", list(df.columns))

    # isnull() marks empty cells as True; sum() counts them.
    missing = df.isnull().sum().sum()
    print("Missing values:", missing)

    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))
