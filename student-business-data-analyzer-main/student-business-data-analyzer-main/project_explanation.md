# Project Explanation – Student & Business Data Analyzer

> This file is for **learning**. It explains every part of the project in simple language so you can understand it and explain it confidently in your viva.

---

## Table of Contents

1. [Objective](#1-objective)
2. [How the Project Is Organised](#2-how-the-project-is-organised)
3. [The Datasets](#3-the-datasets)
4. [Python Collections](#4-python-collections)
5. [NumPy](#5-numpy)
6. [Pandas](#6-pandas)
7. [Functions Used](#7-functions-used)
8. [Program Workflow](#8-program-workflow)
9. [Filtering](#9-filtering)
10. [Sorting](#10-sorting)
11. [Grouping and Aggregation](#11-grouping-and-aggregation)
12. [Frequency Analysis](#12-frequency-analysis)
13. [Numerical Calculations](#13-numerical-calculations)
14. [Report Generation](#14-report-generation)
14b. [Charts with Matplotlib](#14b-charts-with-matplotlib)
15. [Sample Outputs Explained](#15-sample-outputs-explained)
16. [Results](#16-results)
17. [Conclusion](#17-conclusion)
18. [Viva Questions and Answers](#18-viva-questions-and-answers)

---

## 1. Objective

The goal is to build a Python program that **reads data, analyses it and reports useful information**.

We use two kinds of data:
- **Student data** → Who passed? Who is the topper? Which course performs best? Does attendance affect marks?
- **Business data** → How much money did we make? Which product, category, region and month performed best?

We use three tools:

| Tool | What it is | Why we use it |
|---|---|---|
| **Python Collections** | List, Tuple, Dictionary, Set (built into Python) | Basic ways to store groups of data |
| **NumPy** | Library for fast maths on arrays of numbers | mean, median, min, max, std |
| **Pandas** | Library for tables (DataFrames) | load CSV, filter, sort, group, count |
| **Matplotlib** | Library for drawing charts | bar, line, histogram, scatter charts |

---

## 2. How the Project Is Organised

```
student-business-data-analyzer/
├── data/                      → the two CSV datasets
├── src/                       → all the analysis code (split by job)
│   ├── utils.py               → printing titles, reading menu input
│   ├── data_loader.py         → reads CSV files into DataFrames
│   ├── collections_demo.py    → List, Tuple, Dict, Set examples
│   ├── numpy_stats.py         → NumPy statistics
│   ├── student_analysis.py    → all student analysis
│   ├── business_analysis.py   → all business analysis
│   ├── report_generator.py    → creates and saves reports
│   └── charts.py              → Matplotlib charts
├── charts/                    → generated PNG charts
├── reports/                   → generated .txt reports
├── main.py                    → the menu – START HERE
└── requirements.txt           → libraries to install (numpy, pandas, matplotlib)
```

**Why split into many files?** Each file has **one job**. This is called *modular programming*. It makes code:
- easier to read (student code is in one place, business code in another),
- easier to fix (a bug in reports? open `report_generator.py`),
- reusable (`calculate_stats()` is used by both NumPy analysis and reports).

**What is `src/__init__.py`?** An empty file that tells Python "the `src` folder is a *package*". That is what allows `main.py` to write `from src.student_analysis import ...`.

**What is `if __name__ == "__main__":` in `main.py`?** When you run `python main.py`, Python sets `__name__` to `"__main__"`, so `main()` runs. If another file *imports* `main.py`, `main()` does not run automatically.

---

## 3. The Datasets

Both datasets are **CSV files** (Comma-Separated Values). The first line has column names. Each line after that is one record.

### Student Dataset – `data/students.csv` (20 rows)

```
student_id,name,gender,course,math,science,english,attendance
S001,Aarav Sharma,Male,BCA,88,92,79,95
```

| Column | Meaning |
|---|---|
| student_id | Unique ID |
| name, gender | Basic details |
| course | BCA, BBA, BSc or BCom |
| math, science, english | Marks out of 100 |
| attendance | Attendance percentage |

The program **adds** these columns:

| New column | How it is calculated |
|---|---|
| total | math + science + english (out of 300) |
| average | total ÷ 3 |
| result | **Pass** if every subject ≥ 40, otherwise **Fail** |
| grade | A+ (≥90), A (≥75), B (≥60), C (≥40), F (failed) |

### Business Dataset – `data/business_sales.csv` (24 rows)

```
order_id,date,product,category,region,quantity,unit_price
O1001,2026-01-05,Laptop,Electronics,North,2,55000
```

| Column | Meaning |
|---|---|
| order_id | Unique order number |
| date | Order date (Jan–Apr 2026) |
| product | 8 products (Laptop, Desk, Notebook …) |
| category | Electronics, Furniture, Stationery |
| region | North, South, East, West |
| quantity | Units sold |
| unit_price | Price of one unit (Rs) |

The program **adds**:
- `revenue = quantity × unit_price`
- `month` = month name from the date (e.g. "January")

---

## 4. Python Collections

File: `src/collections_demo.py` (Menu option **2**)

Here we use plain Python loops, **not** Pandas, to show how each collection works.

### 4.1 List – ordered and changeable

```python
names = students["name"].tolist()      # Pandas column → Python list
math_marks = students["math"].tolist()

names[:5]                              # slicing → first 5 items
max(math_marks), min(math_marks)       # built-in functions
sorted(math_marks, reverse=True)[:5]   # top 5 marks
names_copy.append("New Student")       # lists can change
```

**Remember:** square brackets `[ ]`, keeps order, allows duplicates, can be changed.

### 4.2 Tuple – ordered but cannot be changed

```python
record = (row["name"], row["course"], int(total))   # ('Aarav Sharma', 'BCA', 259)
name, course, total = records[0]                    # tuple unpacking
best = sorted(records, key=lambda r: r[2], reverse=True)[0]
```

- Each student becomes one fixed record.
- **Unpacking** puts each item into its own variable in one line.
- `key=lambda r: r[2]` means "sort by the 3rd item (total)".

**Why a tuple here?** A record should not change by accident. Tuples are *immutable* (cannot be changed).

### 4.3 Dictionary – key : value pairs

```python
course_count = {}
for course in students["course"]:
    course_count[course] = course_count.get(course, 0) + 1
# {'BCA': 5, 'BBA': 5, 'BSc': 5, 'BCom': 5}
```

- `.get(course, 0)` returns the current count, or **0** if the key does not exist yet.
- We use the same idea to add up revenue per category.
- `.items()` gives key and value together in a loop.

**Remember:** curly brackets `{key: value}`, fast lookup by key, keys are unique.

### 4.4 Set – unique items only

```python
courses = set(students["course"])        # {'BCA', 'BBA', 'BSc', 'BCom'}

good_math & good_attendance              # intersection – in BOTH
good_math - good_attendance              # difference – in first, not in second
good_math | good_attendance              # union – in EITHER
```

**Remember:** duplicates are removed automatically, no order, great for "unique values" and comparing groups.

### Quick comparison

| | List | Tuple | Dictionary | Set |
|---|---|---|---|---|
| Brackets | `[ ]` | `( )` | `{k: v}` | `{ }` |
| Ordered | Yes | Yes | Yes (Python 3.7+) | No |
| Changeable | Yes | **No** | Yes | Yes |
| Duplicates | Allowed | Allowed | Keys unique | **Not allowed** |
| Used for | names, marks | student records | counts, totals | unique courses, regions |

---

## 5. NumPy

File: `src/numpy_stats.py` (Menu option **3**)

**NumPy** = *Numerical Python*. Its main object is the **array**: like a list, but made only for numbers and much faster. You can do maths on the whole array at once without a loop (this is called *vectorised* calculation).

### The main function

```python
def calculate_stats(values):
    arr = np.array(values)
    return {
        "Count":   len(arr),
        "Mean":    round(float(np.mean(arr)), 2),
        "Median":  round(float(np.median(arr)), 2),
        "Minimum": float(np.min(arr)),
        "Maximum": float(np.max(arr)),
        "Std Dev": round(float(np.std(arr)), 2),
    }
```

| Function | Meaning | Simple example `[2, 4, 4, 10]` |
|---|---|---|
| `np.mean` | Average = sum ÷ count | 20 ÷ 4 = **5** |
| `np.median` | Middle value after sorting | (4 + 4) ÷ 2 = **4** |
| `np.min` | Smallest | **2** |
| `np.max` | Largest | **10** |
| `np.std` | How spread out the values are | **3** |

**Standard deviation in simple words:** small std → values are close to the average. Large std → values are very different from each other.

### 2D arrays and `axis`

```python
marks = np.array(students[["math", "science", "english"]])   # shape (20, 3)
totals = np.sum(marks, axis=1)          # axis=1 → across each ROW → total per student
subject_means = np.mean(marks, axis=0)  # axis=0 → down each COLUMN → average per subject
```

Easy way to remember: **axis=0 goes down, axis=1 goes across.**

### Other NumPy functions used

```python
np.where(np.min(marks, axis=1) >= 40, "Pass", "Fail")  # if/else on the whole array
np.argmax(revenue)                                      # POSITION of largest value
np.sum(revenue > np.mean(revenue))                      # count values above average
```

`revenue > mean` gives an array of True/False. `np.sum` counts the Trues (True = 1, False = 0).

---

## 6. Pandas

Files: `data_loader.py`, `student_analysis.py`, `business_analysis.py`

**Pandas** works with tables called **DataFrames** (like an Excel sheet in Python). One column of a DataFrame is a **Series**.

### Loading data

```python
students = pd.read_csv(STUDENT_FILE)       # CSV → DataFrame
```

### Creating new columns

```python
sales["revenue"] = sales["quantity"] * sales["unit_price"]   # row-by-row multiply
sales["date"] = pd.to_datetime(sales["date"])               # text → real date
sales["month"] = sales["date"].dt.month_name()              # 'January', ...
```

### Useful basics

| Code | What it does |
|---|---|
| `df.shape` | (rows, columns) |
| `df.columns` | column names |
| `df.head()` | first 5 rows |
| `df.isnull().sum()` | count missing values |
| `df["col"]` | select one column |
| `df[["a", "b"]]` | select several columns |
| `df.copy()` | make a separate copy |
| `df.to_string(index=False)` | print the table neatly without row numbers |

### File paths (why the program runs from anywhere)

```python
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_DIR, "data")
```

`__file__` is the location of `data_loader.py`. Going up two levels gives the project folder. So the CSVs are always found, whether you run from PyCharm or the terminal.

---

## 7. Functions Used

A **function** is a named block of code that does one job. We define it with `def` and can call it many times.

| File | Function | Job |
|---|---|---|
| utils.py | `print_title`, `print_subtitle` | Print headings |
| | `get_number` | Ask for a valid menu number (repeats until valid) |
| | `pause` | Wait for Enter |
| data_loader.py | `load_students`, `load_business` | Read CSVs, add revenue/month |
| | `show_dataset_info` | Shape, columns, missing values, first rows |
| collections_demo.py | `list_demo`, `tuple_demo`, `dictionary_demo`, `set_demo` | Collections examples |
| numpy_stats.py | `calculate_stats`, `print_stats` | Mean/median/min/max/std |
| | `student_numpy_analysis`, `business_numpy_analysis` | NumPy on each dataset |
| student_analysis.py | `add_results`, `get_grade` | total, average, result, grade |
| | `subject_summary`, `pass_fail_analysis` | Subject stats, pass/fail |
| | `top_students`, `course_toppers` | Toppers |
| | `course_analysis`, `attendance_analysis` | Grouping, attendance |
| | `frequency_analysis`, `filter_by_course`, `sort_students` | Counting, filter, sort |
| business_analysis.py | `sales_overview` | Overall numbers |
| | `revenue_by_category`, `revenue_by_region`, `product_analysis` | Grouping |
| | `monthly_sales`, `category_region_table` | Month trend, pivot table |
| | `frequency_analysis`, `high_value_orders` | Counting, filter |
| | `filter_sales`, `sort_sales` | User-chosen filter/sort |
| report_generator.py | `build_student_report`, `build_business_report` | Build report text |
| | `save_report` | Write to `reports/` folder |
| main.py | `main`, `student_menu`, `business_menu` | Menus |
| | `choose_from_list`, `generate_reports` | Pick option, make reports |

### Input validation (`get_number`)

```python
while True:
    text = input(prompt).strip()
    if text.isdigit():
        number = int(text)
        if min_value <= number <= max_value:
            return number
    print(f"Please enter a number from {min_value} to {max_value}.")
```

If the user types `abc` or `99`, the program does **not** crash. It asks again.

---

## 8. Program Workflow

```
Start (python main.py)
   │
   ▼
Load students.csv  → add total, average, result, grade
Load business_sales.csv → add revenue, month
   │
   ▼
┌──────────── MAIN MENU (while loop) ────────────┐
│ 1 View datasets                                │
│ 2 Collections demo                             │
│ 3 NumPy statistics                             │
│ 4 Student analysis ──► Student sub-menu (1–9)  │
│ 5 Business analysis ─► Business sub-menu (1–10)│
│ 6 Generate reports ──► save .txt files         │
│ 7 Charts ──► show / save PNG charts            │
│ 0 Exit ──► break out of loop                   │
└────────────────────────────────────────────────┘
```

- Data is loaded **once** at the start, so menus are fast.
- `while True:` keeps showing the menu. `break` exits the loop.
- `if / elif` decides which function to call.
- Sub-menus have their own loop. Option **0** returns to the main menu.

---

## 9. Filtering

**Filtering = keeping only the rows that match a condition.**

```python
failed = df[df["result"] == "Fail"]
```

How it works:
1. `df["result"] == "Fail"` → a Series of True/False, one value per row.
2. `df[ ... ]` → keeps only rows where it is True.

Filters used in the project:

| Filter | Code |
|---|---|
| Failed students | `df[df["result"] == "Fail"]` |
| Low attendance | `df[df["attendance"] < 75]` |
| One course | `df[df["course"] == course]` |
| High-value orders | `sales[sales["revenue"] > 50000]` |
| One region/category/product | `sales[sales[column] == value]` |

---

## 10. Sorting

```python
df.sort_values("total", ascending=False)    # highest first
df.sort_values("attendance")                # lowest first (default)
```

- `ascending=True` → small to big (default)
- `ascending=False` → big to small
- `.head(5)` after sorting → **top 5**. This is how toppers are found.

---

## 11. Grouping and Aggregation

**Grouping = split rows into groups, calculate something for each group, combine the results.** (Called *split → apply → combine*.)

```python
df.groupby("course").agg(
    students=("student_id", "count"),
    avg_marks=("average", "mean"),
    avg_attendance=("attendance", "mean"),
    passed=("result", lambda r: (r == "Pass").sum()),
)
```

Read it as: *"For each course, count students, average their marks and attendance, and count how many passed."*

Format: `new_column_name=("existing_column", "calculation")`

Common calculations: `sum`, `mean`, `count`, `min`, `max`, `first`.

### Other grouping tools

```python
df.groupby("course")["total"].idxmax()        # row of the topper in each course

sales.pivot_table(index="category", columns="region",
                  values="revenue", aggfunc="sum", fill_value=0)
```

A **pivot table** puts one category on rows and another on columns, like a cross table in Excel.

---

## 12. Frequency Analysis

**Frequency = how many times each value appears.**

```python
df["course"].value_counts()
sales["product"].value_counts()
```

Output:
```
product
Laptop          4
Office Chair    3
...
Bookshelf       2
```

For the grade distribution we use `.reindex(["A+", "A", "B", "C", "F"], fill_value=0)` so grades always print in order and a missing grade shows 0.

In `collections_demo.py` we did the **same thing manually** with a dictionary. `value_counts()` is the Pandas shortcut.

---

## 13. Numerical Calculations

| Calculation | Where | Code |
|---|---|---|
| Total marks | Pandas | `df[SUBJECTS].sum(axis=1)` |
| Average marks | Pandas | `df[SUBJECTS].mean(axis=1)` |
| Pass check | Pandas | `df[SUBJECTS].min(axis=1) >= 40` |
| Percentage | NumPy | `totals / 300 * 100` |
| Revenue | Pandas | `quantity * unit_price` |
| Revenue share % | Pandas | `revenue / revenue.sum() * 100` |
| Mean, median, min, max, std | NumPy | `calculate_stats()` |
| Pass rate | Python | `pass_count / len(df) * 100` |

---

## 14. Report Generation

File: `src/report_generator.py` (Menu option **6**)

1. Build a **list of lines** (strings).
2. Add the overview, statistics, tables (`.to_string()`) and insights.
3. Join the lines with `"\n".join(lines)` into one big string.
4. Save it to a file:

```python
os.makedirs(REPORTS_DIR, exist_ok=True)       # create folder if missing
with open(path, "w", encoding="utf-8") as file:
    file.write(text + "\n")
```

- `"w"` = write mode (creates or overwrites the file).
- `with` closes the file automatically, even if there is an error.

Output files: `reports/student_report.txt` and `reports/business_report.txt`.

---

## 14b. Charts with Matplotlib

File: `src/charts.py` (Menu option **7**)

**Matplotlib** is the most common Python library for drawing charts. A chart shows a pattern at a glance that is hard to see in a table of numbers.

### The 4 steps every chart follows

```python
# 1. Prepare data with Pandas
course_avg = df.groupby("course")["average"].mean().sort_values(ascending=False)

# 2. Create a figure (whole image) and axes (the plot area)
fig, ax = plt.subplots(figsize=(7, 4.5))

# 3. Draw
bars = ax.bar(course_avg.index, course_avg.values, color=BLUE)

# 4. Title, labels, save
ax.set_title("Average Marks by Course")
ax.set_xlabel("Course")
ax.set_ylabel("Average marks")
fig.savefig("charts/student_course_average.png")
```

- **figure** = the whole picture. **axes** = the box where the chart is drawn.
- `figsize=(7, 4.5)` = width and height in inches.
- `fig.savefig()` saves a PNG. `plt.show()` opens a window on screen.

### The 10 charts

| Chart | Type | Matplotlib function | What it shows |
|---|---|---|---|
| Average Marks by Subject | Bar | `ax.bar` | Science and English slightly higher than Math |
| Average Marks by Course | Bar | `ax.bar` | BCA best, BCom lowest |
| Pass / Fail by Course | Grouped bar | `ax.bar` (two shifted sets) | BCom has the most failures (2) |
| Distribution of Average Marks | Histogram | `ax.hist` | How many students fall in each 10-mark range |
| Attendance vs Average Marks | Scatter | `ax.scatter` | Higher attendance → higher marks; all fails are left of 75% |
| Revenue by Category | Bar | `ax.bar` | Electronics far ahead |
| Revenue by Region | Bar | `ax.bar` | East, South, North close; West much lower |
| Monthly Revenue Trend | Line | `ax.plot` | March is the best month |
| Revenue by Product | Horizontal bar | `ax.barh` | Laptop earns the most |
| Revenue by Category in Each Region | Grouped bar | `ax.bar` + `pivot_table` | Electronics leads in every region |

### Which chart for which job?

| Job | Best chart |
|---|---|
| Compare categories (courses, regions) | **Bar chart** |
| Long category names (products) | **Horizontal bar chart** |
| Change over time (months) | **Line chart** |
| How values are spread (marks ranges) | **Histogram** |
| Relationship between two numbers (attendance & marks) | **Scatter plot** |
| Compare two groups inside each category | **Grouped bar chart** |

**Why no pie chart?** People compare bar lengths much more accurately than slice angles. With bars, you can see exactly which value is bigger and by how much.

### Grouped bars – how the bars sit side by side

```python
width = 0.38
for i, result in enumerate(["Pass", "Fail"]):
    shift = (i - 0.5) * width          # Pass → -0.19, Fail → +0.19
    ax.bar([p + shift for p in positions], table[result], width=width, label=result)
```

Each course has a position (0, 1, 2, 3). Pass bars move a little left and Fail bars a little right, so they sit next to each other.

### Histogram – what are bins?

```python
ax.hist(df["average"], bins=range(20, 101, 10))
```

`bins` are the range edges: 20–30, 30–40, …, 90–100. The height of each bar = number of students whose average falls in that range.

### Making charts clean and readable

| Code | Why |
|---|---|
| `style_axes()` helper | Same look for every chart, written once |
| Hide top/right spines | Less clutter |
| Light grid, `set_axisbelow(True)` | Grid helps reading values but stays behind bars |
| `add_bar_labels()` | Exact value on each bar |
| `money_axis()` | Shows `100K` instead of `100000` |
| `MaxNLocator(integer=True)` | Student counts are whole numbers, so no `2.5` ticks |
| `fig.tight_layout()` | Stops labels getting cut off |
| Fixed colours (`RESULT_COLORS`) | Pass is always blue, Fail always orange, in every chart |
| Colour-blind friendly colours | Blue / orange / aqua can be told apart by most people |
| Legend on multi-colour charts | Colour is never the only way to know what a bar means |

---

## 15. Sample Outputs Explained

### Toppers
```
        name course  total  average grade
 Ananya Iyer    BCA    275    91.67    A+
  Saanvi Das    BSc    272    90.67    A+
Nisha Kapoor   BCom    269    89.67     A
```
Sorted by `total` (highest first), first 5 rows taken. Ananya scored 275/300 → average 91.67 → grade A+.

### Pass / Fail
```
Passed: 15   Failed: 5   Pass rate: 75.0%
```
A student fails if **any one** subject is below 40. Aditya Rao averages 44.33 but scored 39 in Science, so he fails.

### Attendance vs marks
```
Average marks with attendance >= 75%: 74.78
Average marks with attendance <  75%: 37.27
```
Students with good attendance score about **twice** as much. All 5 failed students have attendance below 75%.

### NumPy statistics – Math
```
   Mean    : 64.3
   Median  : 68.5
   Std Dev : 21.41
```
Median is higher than mean → a few very low marks (25, 29) pull the average down. A std of 21 means marks are quite spread out.

### Revenue by category
```
             orders  units  revenue  share_%
Electronics      10     53   785000    81.21
Furniture         8     27   159000    16.45
Stationery        6    450    22600     2.34
```
Stationery sells the **most units** (450) but earns the **least money**, because items are cheap. Electronics earns 81% of revenue from only 53 units.

### Revenue statistics
```
   Mean    : 40,275.0
   Median  : 23,250.0
```
Mean is much higher than median → a few very large Laptop orders raise the average. In such cases the median shows a "typical" order better.

---

## 16. Results

**Student dataset**
- 20 students, 4 courses (5 each), 10 male and 10 female
- Pass rate **75%** (15 passed, 5 failed)
- Overall topper: **Ananya Iyer (BCA) – 275/300**
- Best course: **BCA** (avg 69.53). Weakest: **BCom** (avg 59.27)
- Class average 65.40, average attendance 80.9%
- All failed students have attendance below 75% → attendance strongly affects results

**Business dataset**
- 24 orders, 530 units, total revenue **Rs 966,600**
- Top category: **Electronics (81.2%)**
- Top region: **East (Rs 284,600)**. Weakest: **West**
- Top product by revenue: **Laptop**. By units: **Pen Pack**
- Best month: **March (Rs 319,100)**
- 7 high-value orders (> Rs 50,000) make up **73.5%** of revenue

---

## 17. Conclusion

This project shows how Python can turn raw CSV data into useful information:
- **Collections** store and organise data in basic forms.
- **NumPy** does fast and accurate numerical calculations.
- **Pandas** makes filtering, sorting, grouping and counting easy with very little code.
- The **menu-driven design** lets any user explore the data without changing code.
- **Matplotlib charts** make patterns visible at a glance.
- **Reports** save the important findings for later use.

The same approach can be used for any real dataset, like hospital records, sales data or exam results.

---

## 18. Viva Questions and Answers

### General

**Q1. What does your project do?**
It loads a student dataset and a business sales dataset from CSV files, analyses them with Python Collections, NumPy and Pandas, and shows results through a menu. It can also save summary reports as text files.

**Q2. Why did you split the code into multiple files?**
Each file has one job (modular programming). This makes the code easier to read, test, fix and reuse.

**Q3. What is the purpose of `requirements.txt`?**
It lists the external libraries (numpy, pandas). Anyone can install them with `pip install -r requirements.txt`.

**Q4. What is a virtual environment?**
A separate Python setup for one project, so its libraries do not clash with other projects.

**Q5. What does `if __name__ == "__main__":` do?**
It runs `main()` only when the file is run directly, not when it is imported by another file.

### Python Collections

**Q6. Difference between a list and a tuple?**
A list can be changed (mutable) and uses `[ ]`. A tuple cannot be changed (immutable) and uses `( )`. I used tuples for student records so they cannot be changed by mistake.

**Q7. Where did you use a dictionary?**
To count students per course and to add up revenue per category: `count[key] = count.get(key, 0) + 1`.

**Q8. What does `dict.get(key, 0)` do?**
It returns the value for the key, or 0 if the key does not exist, so there is no KeyError.

**Q9. Why use a set?**
A set stores only unique values. I used it for unique courses, regions and products, and for intersection, union and difference between groups of students.

**Q10. What is tuple unpacking?**
Assigning each item of a tuple to a variable in one line: `name, course, total = record`.

### NumPy

**Q11. What is NumPy and why use it?**
A library for fast numerical calculation using arrays. It does maths on the whole array at once, which is faster and shorter than loops.

**Q12. Difference between mean and median?**
Mean is the average (sum ÷ count). Median is the middle value after sorting. The median is not affected much by very large or very small values.

**Q13. What is standard deviation?**
It measures how spread out values are from the mean. Small = values close together, large = values spread out.

**Q14. What does `axis=0` and `axis=1` mean?**
`axis=0` calculates down each column (e.g. average per subject). `axis=1` calculates across each row (e.g. total per student).

**Q15. What does `np.where` do?**
It is a vectorised if/else: `np.where(condition, value_if_true, value_if_false)`. I used it to mark Pass/Fail.

**Q16. What does `np.argmax` return?**
The position (index) of the largest value, not the value itself.

### Pandas

**Q17. What is a DataFrame?**
A table with rows and columns, like an Excel sheet. One column is called a Series.

**Q18. How do you load a CSV?**
`pd.read_csv("file.csv")`

**Q19. How do you filter rows?**
With a condition inside brackets: `df[df["result"] == "Fail"]`. The condition makes True/False values and only True rows are kept.

**Q20. How do you filter with two conditions?**
Use `&` (and) or `|` (or) with brackets: `df[(df["math"] > 75) & (df["attendance"] > 90)]`.

**Q21. How do you sort?**
`df.sort_values("total", ascending=False)` sorts from highest to lowest.

**Q22. What does `groupby` do?**
It splits data into groups based on a column, applies a calculation to each group and combines the results. Example: average marks per course.

**Q23. What is `agg()`?**
It applies one or more calculations (sum, mean, count …) in one step, usually after `groupby`.

**Q24. What does `value_counts()` do?**
It counts how many times each unique value appears. It is used for frequency analysis.

**Q25. What is a pivot table?**
A summary table with one column's values as rows, another's as columns, and an aggregated value in the cells. Example: revenue by category × region.

**Q26. How did you create the revenue column?**
`sales["revenue"] = sales["quantity"] * sales["unit_price"]`. Pandas multiplies row by row automatically.

**Q27. How did you get the month from the date?**
Converted it with `pd.to_datetime()`, then used `.dt.month_name()`.

**Q28. How do you check missing values?**
`df.isnull().sum()` counts empty cells in each column.

**Q29. Why use `df.copy()` in `add_results`?**
So the original DataFrame is not changed. We work on a separate copy.

### Logic and Results

**Q30. How is pass/fail decided?**
A student passes only if they score at least 40 in **every** subject. We check the lowest of the three marks.

**Q31. How did you find toppers?**
Sort by total marks in descending order and take the first 5 with `.head(5)`. For each course's topper I used `groupby("course")["total"].idxmax()`.

**Q32. What happens if the user types a wrong menu option?**
`get_number()` checks the input and asks again. The program does not crash.

**Q33. How are reports saved?**
The report text is built as a list of lines, joined into one string, and written with `open(path, "w")` inside a `with` block.

**Q34. What is the main insight from the student data?**
Attendance strongly affects results. All failed students have attendance below 75%, and their average marks (37.27) are about half of those with good attendance (74.78).

**Q35. What is the main insight from the business data?**
Electronics brings 81% of revenue even though Stationery sells the most units. High-priced products drive revenue more than high sales volume.

**Q36. How can this project be improved?**
Read Excel files, let the user upload their own dataset, store data in a database, or build a web interface.

### Matplotlib

**Q37. What is Matplotlib?**
A Python library for drawing charts such as bar, line, histogram and scatter charts.

**Q38. What is the difference between figure and axes?**
The figure is the whole image. The axes is the plot area inside it where data is drawn. `fig, ax = plt.subplots()` creates both.

**Q39. Difference between `plt.show()` and `savefig()`?**
`plt.show()` opens the chart in a window. `fig.savefig("file.png")` saves it as an image file.

**Q40. When do you use a line chart vs a bar chart?**
A line chart is for change over time (monthly revenue). A bar chart is for comparing categories (courses, regions).

**Q41. Difference between a histogram and a bar chart?**
A bar chart compares separate categories. A histogram shows how numeric values are spread across ranges (bins).

**Q42. What does your scatter plot show?**
Each dot is a student: x = attendance, y = average marks. The dots rise to the right, so higher attendance goes with higher marks. All failed students are below 75% attendance.

**Q43. Why didn't you use a pie chart?**
Bars are easier to compare accurately than pie slices. You can see exact differences between values.

**Q44. Why did you use `tight_layout()`?**
It adjusts spacing automatically so titles and labels are not cut off.
