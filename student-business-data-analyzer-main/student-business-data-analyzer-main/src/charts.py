"""
charts.py
---------
Creates charts (graphs) with Matplotlib and saves them as PNG images
in the "charts" folder.

Every chart function follows the same 4 steps:
  1. Prepare the data with Pandas (groupby, value_counts, ...)
  2. Create a figure (the whole image) and axes (the plot area)
  3. Draw bars / lines / points
  4. Add title and labels, then save the image

Why bar charts and not pie charts?
People compare lengths much more accurately than angles or slices,
so bars make it easy to see which value is bigger.
"""

import os

import matplotlib.pyplot as plt
import pandas as pd

from src.data_loader import PROJECT_DIR
from src.student_analysis import SUBJECTS, PASS_MARK, LOW_ATTENDANCE
from src.business_analysis import MONTH_ORDER

CHARTS_DIR = os.path.join(PROJECT_DIR, "charts")

# ---- Colours (one place, used by every chart) ----
# These colours were chosen to be easy to tell apart, also for people
# with colour blindness. Each colour always means the same thing.
BLUE = "#257de0"     # main colour for single-series charts, and "Pass"
ORANGE = "#f47230"   # "Fail" / second group
AQUA = "#00b894"     # third group
TEXT = "#191919"     # titles and value labels
MUTED = "#666666"    # axis labels and tick labels
GRID = "#e7e7e7"     # light grid lines
AXIS = "#c2c2c2"     # bottom axis line

RESULT_COLORS = {"Pass": BLUE, "Fail": ORANGE}
CATEGORY_COLORS = {"Electronics": BLUE, "Furniture": ORANGE, "Stationery": AQUA}


def style_axes(ax, title, xlabel, ylabel, grid_axis="y"):
    """Give every chart the same clean look."""
    ax.set_title(title, fontsize=13, color=TEXT, loc="left", pad=12)
    ax.set_xlabel(xlabel, color=MUTED)
    ax.set_ylabel(ylabel, color=MUTED)
    ax.tick_params(colors=MUTED, length=0)

    # Hide the box around the chart, keep only a light bottom/left line.
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)

    # Light grid lines drawn BEHIND the bars.
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def add_bar_labels(ax, bars, money=False):
    """Write the value on top of each bar."""
    for bar in bars:
        height = bar.get_height()
        label = f"Rs {height:,.0f}" if money else f"{height:g}"
        ax.annotate(label,
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom", fontsize=9, color=TEXT)


def money_axis(ax, axis="y"):
    """Show axis numbers as 50K, 100K ... instead of 50000, 100000."""
    formatter = plt.FuncFormatter(lambda value, _: f"{value / 1000:,.0f}K")
    if axis == "y":
        ax.yaxis.set_major_formatter(formatter)
    else:
        ax.xaxis.set_major_formatter(formatter)


def save_chart(fig, filename):
    """Save the figure as a PNG file and return its path."""
    os.makedirs(CHARTS_DIR, exist_ok=True)
    path = os.path.join(CHARTS_DIR, filename)
    fig.tight_layout()                       # stop labels being cut off
    fig.savefig(path, dpi=120, facecolor="white")
    return path


# =========================== STUDENT CHARTS ===========================

def chart_subject_average(df):
    """Bar chart: average marks in each subject."""
    averages = df[SUBJECTS].mean().round(1)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar([s.title() for s in SUBJECTS], averages,
                  color=BLUE, width=0.55)
    add_bar_labels(ax, bars)
    ax.set_ylim(0, 100)
    style_axes(ax, "Average Marks by Subject", "Subject", "Average marks (out of 100)")
    return save_chart(fig, "student_subject_average.png"), fig


def chart_course_average(df):
    """Bar chart: average marks of each course, highest first."""
    course_avg = df.groupby("course")["average"].mean().round(1).sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(course_avg.index, course_avg.values, color=BLUE, width=0.55)
    add_bar_labels(ax, bars)
    ax.set_ylim(0, 100)
    style_axes(ax, "Average Marks by Course", "Course", "Average marks (out of 100)")
    return save_chart(fig, "student_course_average.png"), fig


def chart_pass_fail(df):
    """Bar chart: number of students who passed and failed in each course."""
    # crosstab counts combinations: rows = course, columns = result.
    table = pd.crosstab(df["course"], df["result"]).reindex(columns=["Pass", "Fail"], fill_value=0)

    courses = list(table.index)
    positions = range(len(courses))
    width = 0.38

    fig, ax = plt.subplots(figsize=(7, 4.5))
    # Two bars side by side for each course (shifted left and right).
    for i, result in enumerate(["Pass", "Fail"]):
        shift = (i - 0.5) * width
        bars = ax.bar([p + shift for p in positions], table[result], width=width,
                      color=RESULT_COLORS[result], label=result,
                      edgecolor="white", linewidth=2)
        add_bar_labels(ax, bars)
    ax.set_xticks(list(positions))
    ax.set_xticklabels(courses)
    ax.set_ylim(0, table.values.max() + 1)
    ax.legend(frameon=False, labelcolor=MUTED)
    style_axes(ax, "Pass / Fail Count by Course", "Course", "Number of students")
    return save_chart(fig, "student_pass_fail.png"), fig


def chart_marks_histogram(df):
    """Histogram: how many students fall into each marks range."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    # bins = the edges of each range: 20-30, 30-40, ..., 90-100
    ax.hist(df["average"], bins=range(20, 101, 10), color=BLUE,
            edgecolor="white", linewidth=2)
    ax.axvline(PASS_MARK, color=MUTED, linestyle="--", linewidth=1)
    ax.set_ylim(0, ax.get_ylim()[1] + 1)          # space above bars for the label
    ax.text(PASS_MARK + 1, ax.get_ylim()[1] - 0.4, f"Pass mark ({PASS_MARK})",
            color=MUTED, fontsize=9, va="top")
    # Student counts are whole numbers, so show only whole-number ticks.
    ax.yaxis.set_major_locator(plt.MaxNLocator(integer=True))
    style_axes(ax, "Distribution of Average Marks", "Average marks", "Number of students")
    return save_chart(fig, "student_marks_distribution.png"), fig


def chart_attendance_vs_marks(df):
    """Scatter plot: attendance (x) against average marks (y), coloured by result."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for result in ["Pass", "Fail"]:
        group = df[df["result"] == result]
        ax.scatter(group["attendance"], group["average"], s=60,
                   color=RESULT_COLORS[result], label=result,
                   edgecolor="white", linewidth=1.5)
    ax.axvline(LOW_ATTENDANCE, color=MUTED, linestyle="--", linewidth=1)
    ax.text(LOW_ATTENDANCE - 0.7, 93, f"{LOW_ATTENDANCE}% attendance",
            color=MUTED, fontsize=9, ha="right", va="top")
    ax.set_ylim(25, 95)
    ax.legend(frameon=False, labelcolor=MUTED, loc="lower right")
    style_axes(ax, "Attendance vs Average Marks", "Attendance (%)", "Average marks",
               grid_axis="both")
    return save_chart(fig, "student_attendance_vs_marks.png"), fig


# =========================== BUSINESS CHARTS ===========================

def chart_revenue_by_category(sales):
    """Bar chart: total revenue of each category."""
    revenue = sales.groupby("category")["revenue"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(revenue.index, revenue.values, color=BLUE, width=0.55)
    add_bar_labels(ax, bars, money=True)
    money_axis(ax)
    style_axes(ax, "Revenue by Category", "Category", "Revenue (Rs)")
    return save_chart(fig, "business_revenue_by_category.png"), fig


def chart_revenue_by_region(sales):
    """Bar chart: total revenue of each region."""
    revenue = sales.groupby("region")["revenue"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(revenue.index, revenue.values, color=BLUE, width=0.55)
    add_bar_labels(ax, bars, money=True)
    money_axis(ax)
    style_axes(ax, "Revenue by Region", "Region", "Revenue (Rs)")
    return save_chart(fig, "business_revenue_by_region.png"), fig


def chart_monthly_revenue(sales):
    """Line chart: revenue for each month (shows the trend over time)."""
    monthly = sales.groupby("month")["revenue"].sum()
    monthly = monthly.reindex([m for m in MONTH_ORDER if m in monthly.index])

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(monthly.index, monthly.values, color=BLUE, linewidth=2,
            marker="o", markersize=8, markeredgecolor="white", markeredgewidth=1.5)
    # Label only the highest month, so the chart stays clean.
    best = monthly.idxmax()
    ax.annotate(f"Best: Rs {monthly[best]:,}", xy=(best, monthly[best]),
                xytext=(0, 10), textcoords="offset points",
                ha="center", fontsize=9, color=TEXT)
    ax.set_ylim(0, monthly.max() * 1.2)
    money_axis(ax)
    style_axes(ax, "Monthly Revenue Trend", "Month", "Revenue (Rs)")
    return save_chart(fig, "business_monthly_revenue.png"), fig


def chart_product_revenue(sales):
    """Horizontal bar chart: revenue of each product (long names fit better)."""
    revenue = sales.groupby("product")["revenue"].sum().sort_values()

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.barh(revenue.index, revenue.values, color=BLUE, height=0.6)
    for bar in bars:
        ax.annotate(f"Rs {bar.get_width():,.0f}",
                    xy=(bar.get_width(), bar.get_y() + bar.get_height() / 2),
                    xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=9, color=TEXT)
    ax.set_xlim(0, revenue.max() * 1.25)
    money_axis(ax, axis="x")
    style_axes(ax, "Revenue by Product", "Revenue (Rs)", "", grid_axis="x")
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_visible(True)
    ax.spines["left"].set_color(AXIS)
    return save_chart(fig, "business_product_revenue.png"), fig


def chart_category_by_region(sales):
    """Grouped bar chart: revenue of each category inside each region."""
    table = sales.pivot_table(index="region", columns="category",
                              values="revenue", aggfunc="sum", fill_value=0)
    regions = list(table.index)
    categories = list(table.columns)
    width = 0.26

    fig, ax = plt.subplots(figsize=(8, 4.8))
    for i, category in enumerate(categories):
        shift = (i - 1) * width                 # -width, 0, +width
        ax.bar([p + shift for p in range(len(regions))], table[category],
               width=width, color=CATEGORY_COLORS[category], label=category,
               edgecolor="white", linewidth=2)
    ax.set_xticks(range(len(regions)))
    ax.set_xticklabels(regions)
    money_axis(ax)
    ax.legend(frameon=False, labelcolor=MUTED)
    style_axes(ax, "Revenue by Category in Each Region", "Region", "Revenue (Rs)")
    return save_chart(fig, "business_category_by_region.png"), fig


# =========================== RUN GROUPS ===========================

STUDENT_CHARTS = [chart_subject_average, chart_course_average, chart_pass_fail,
                  chart_marks_histogram, chart_attendance_vs_marks]
BUSINESS_CHARTS = [chart_revenue_by_category, chart_revenue_by_region,
                   chart_monthly_revenue, chart_product_revenue,
                   chart_category_by_region]


def make_charts(chart_functions, data, show=True):
    """
    Run each chart function, save its PNG and print the path.
    If show is True, open the charts in windows (close them to continue).
    """
    for chart_function in chart_functions:
        path, fig = chart_function(data)
        print("Saved:", path)
        if not show:
            plt.close(fig)        # free memory when not displaying
    if show:
        print("\nClose the chart windows to return to the menu.")
        plt.show()
