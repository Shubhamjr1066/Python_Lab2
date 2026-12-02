# Student & Business Data Analyzer

A menu-driven Python application that processes and analyzes a **Student dataset** and a **Business Sales dataset** using **Python Collections**, **NumPy** and **Pandas**, visualizes results with **Matplotlib**, and generates summary reports.

---

## Objectives

- Apply Python Collections (List, Tuple, Dictionary, Set) to real data.
- Perform numerical analysis with NumPy (mean, median, min, max, standard deviation).
- Use Pandas for loading, filtering, sorting, grouping, aggregation and frequency analysis.
- Analyze student performance and business sales to find useful insights.
- Visualize results with Matplotlib charts.
- Generate summarized analytical reports.

## Features

**Student Analysis**
- Total, average, Pass/Fail result and grade for every student
- Subject-wise summary (average, highest, lowest)
- Pass/Fail analysis with list of failed students
- Top 5 toppers and topper of each course
- Course-wise grouping (average marks, attendance, pass count)
- Attendance analysis (low-attendance students, attendance vs marks)
- Frequency analysis (course, gender, grade)
- Filter by course and sort by any column

**Business Analysis**
- Sales overview (orders, units, revenue, average order value)
- Revenue by category, region and product
- Monthly sales trend
- Category × Region pivot table
- Frequency analysis (orders per product, category, region)
- High-value order detection
- Filter by region / category / product and sort by any column

**Other**
- Python Collections demonstration (List, Tuple, Dictionary, Set)
- NumPy statistics for marks, attendance, revenue and quantity
- Summary reports saved as `.txt` files in `reports/`
- 10 Matplotlib charts (bar, grouped bar, histogram, line, scatter) saved as PNG in `charts/`

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core language |
| NumPy | Numerical calculations |
| Pandas | Data loading and analysis |
| Matplotlib | Charts and visualization |
| PyCharm | IDE used for development |

## Folder Structure

```
student-business-data-analyzer/
├── charts/                     # Generated PNG charts
├── data/
│   ├── students.csv            # Student dataset (20 records)
│   └── business_sales.csv      # Business sales dataset (24 records)
├── src/
│   ├── __init__.py
│   ├── utils.py                # Printing and input helpers
│   ├── data_loader.py          # Loads CSV files with Pandas
│   ├── collections_demo.py     # List, Tuple, Dictionary, Set
│   ├── numpy_stats.py          # NumPy statistical calculations
│   ├── student_analysis.py     # Student data analysis
│   ├── business_analysis.py    # Business data analysis
│   ├── report_generator.py     # Builds and saves summary reports
│   └── charts.py               # Matplotlib charts
├── reports/                    # Generated reports are saved here
├── main.py                     # Entry point (menu-driven app)
├── requirements.txt
├── project_explanation.md      # Detailed project explanation
└── README.md
```

## Datasets

| Dataset | Columns |
|---|---|
| `students.csv` | student_id, name, gender, course, math, science, english, attendance |
| `business_sales.csv` | order_id, date, product, category, region, quantity, unit_price |

`revenue` (quantity × unit_price) and `month` are calculated by the program.

## Installation

```bash
git clone <your-repository-url>
cd student-business-data-analyzer

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

## How to Run

**Terminal**
```bash
python main.py
```

**PyCharm**
1. *File → Open* → select the project folder.
2. *Settings → Project → Python Interpreter* → select or create the `venv` interpreter.
3. Install packages from `requirements.txt` if PyCharm asks.
4. Right-click `main.py` → **Run 'main'**.

## Menu

```
============================================================
              STUDENT & BUSINESS DATA ANALYZER
============================================================
  1. View datasets
  2. Python Collections demo (List, Tuple, Dict, Set)
  3. NumPy statistics
  4. Student analysis
  5. Business analysis
  6. Generate summary reports
  7. Charts (Matplotlib)
  0. Exit
```

## Charts

| | |
|---|---|
| ![Attendance vs marks](charts/student_attendance_vs_marks.png) | ![Pass/Fail by course](charts/student_pass_fail.png) |
| ![Revenue by category in each region](charts/business_category_by_region.png) | ![Monthly revenue](charts/business_monthly_revenue.png) |

All 10 charts are in the [`charts/`](charts) folder.

## Sample Results

| Metric | Result |
|---|---|
| Pass rate | 75% (15 of 20 students) |
| Overall topper | Ananya Iyer – 275/300 |
| Best course | BCA (average 69.53) |
| Total revenue | Rs 966,600 |
| Top category | Electronics (81.2% of revenue) |
| Top region | East |
| Best month | March |

## Project Details

- **Subject:** Python Programming – Data Processing and Analysis
- **Topic:** Student & Business Data Analysis using Python Collections, NumPy and Pandas
- **Submitted by:** *Your Name*
- **Roll No.:** *Your Roll Number*
