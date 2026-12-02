"""
report_generator.py
-------------------
Builds summary reports as text and saves them in the "reports" folder.

Each report is built as a LIST of lines, then joined into one string
and written to a .txt file.
"""

import os
from datetime import datetime

from src.data_loader import PROJECT_DIR
from src.numpy_stats import calculate_stats
from src.student_analysis import SUBJECTS, LOW_ATTENDANCE
from src.business_analysis import MONTH_ORDER

REPORTS_DIR = os.path.join(PROJECT_DIR, "reports")


def stats_lines(title, values):
    """Turn a NumPy stats dictionary into report lines."""
    lines = [title]
    for name, value in calculate_stats(values).items():
        lines.append(f"   {name:<8}: {value:,}")
    return lines


def build_student_report(df):
    """Return the student summary report as one string.
    df must already have total/average/result/grade columns."""
    passed = (df["result"] == "Pass").sum()
    lines = [
        "=" * 60,
        "STUDENT PERFORMANCE SUMMARY REPORT".center(60),
        f"Generated: {datetime.now():%Y-%m-%d %H:%M}".center(60),
        "=" * 60,
        "",
        "1. OVERVIEW",
        f"   Total students   : {len(df)}",
        f"   Courses          : {', '.join(sorted(df['course'].unique()))}",
        f"   Passed / Failed  : {passed} / {len(df) - passed}",
        f"   Pass rate        : {passed / len(df) * 100:.1f}%",
        f"   Class average    : {df['average'].mean():.2f}",
        f"   Avg attendance   : {df['attendance'].mean():.2f}%",
        "",
        "2. SUBJECT STATISTICS (NumPy)",
    ]
    for subject in SUBJECTS:
        lines += stats_lines(f"  {subject.title()}:", df[subject])

    toppers = df.sort_values("total", ascending=False).head(5)
    lines += ["", "3. TOP 5 STUDENTS",
              toppers[["name", "course", "total", "average", "grade"]].to_string(index=False)]

    course = df.groupby("course").agg(
        students=("student_id", "count"),
        avg_marks=("average", "mean"),
        avg_attendance=("attendance", "mean"),
    ).round(2).sort_values("avg_marks", ascending=False)
    lines += ["", "4. COURSE-WISE PERFORMANCE", course.to_string()]

    failed = df[df["result"] == "Fail"]
    lines += ["", "5. FAILED STUDENTS",
              failed[["name", "course"] + SUBJECTS].to_string(index=False)]

    low = df[df["attendance"] < LOW_ATTENDANCE]
    lines += ["", f"6. LOW ATTENDANCE (< {LOW_ATTENDANCE}%)",
              low[["name", "course", "attendance"]].to_string(index=False)]

    lines += ["", "7. GRADE DISTRIBUTION",
              df["grade"].value_counts().reindex(["A+", "A", "B", "C", "F"], fill_value=0).to_string()]

    best_course = course.index[0]
    # How many failed students ALSO have low attendance?
    failed_low = (failed["attendance"] < LOW_ATTENDANCE).sum()
    lines += ["", "8. KEY INSIGHTS",
              f"   - Overall topper: {toppers.iloc[0]['name']} ({toppers.iloc[0]['total']}/300)",
              f"   - Best performing course: {best_course}",
              f"   - {failed_low} of {len(failed)} failed students have attendance "
              f"below {LOW_ATTENDANCE}%.",
              "", "=" * 60]
    return "\n".join(lines)


def build_business_report(sales):
    """Return the business summary report as one string."""
    lines = [
        "=" * 60,
        "BUSINESS SALES SUMMARY REPORT".center(60),
        f"Generated: {datetime.now():%Y-%m-%d %H:%M}".center(60),
        "=" * 60,
        "",
        "1. OVERVIEW",
        f"   Total orders       : {len(sales)}",
        f"   Total units sold   : {sales['quantity'].sum():,}",
        f"   Total revenue      : Rs {sales['revenue'].sum():,}",
        f"   Average order value: Rs {sales['revenue'].mean():,.2f}",
        "",
        "2. REVENUE STATISTICS (NumPy)",
    ]
    lines += stats_lines("  Revenue per order:", sales["revenue"])

    category = sales.groupby("category")["revenue"].sum().sort_values(ascending=False)
    lines += ["", "3. REVENUE BY CATEGORY", category.to_string()]

    region = sales.groupby("region")["revenue"].sum().sort_values(ascending=False)
    lines += ["", "4. REVENUE BY REGION", region.to_string()]

    product = sales.groupby("product").agg(
        units=("quantity", "sum"), revenue=("revenue", "sum")
    ).sort_values("revenue", ascending=False)
    lines += ["", "5. PRODUCT PERFORMANCE", product.to_string()]

    monthly = sales.groupby("month")["revenue"].sum()
    monthly = monthly.reindex([m for m in MONTH_ORDER if m in monthly.index])
    lines += ["", "6. MONTHLY REVENUE", monthly.to_string()]

    lines += ["", "7. ORDER FREQUENCY BY PRODUCT", sales["product"].value_counts().to_string()]

    lines += ["", "8. KEY INSIGHTS",
              f"   - Top category: {category.index[0]} "
              f"({category.iloc[0] / category.sum() * 100:.1f}% of revenue)",
              f"   - Top region: {region.index[0]}",
              f"   - Top product by revenue: {product.index[0]}",
              f"   - Top product by units: {product['units'].idxmax()}",
              f"   - Best month: {monthly.idxmax()}",
              "", "=" * 60]
    return "\n".join(lines)


def save_report(text, filename):
    """Write the report text into reports/<filename> and return the path."""
    os.makedirs(REPORTS_DIR, exist_ok=True)   # create folder if missing
    path = os.path.join(REPORTS_DIR, filename)
    with open(path, "w", encoding="utf-8") as file:
        file.write(text + "\n")
    return path
