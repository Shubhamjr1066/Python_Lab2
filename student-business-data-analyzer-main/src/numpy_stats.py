"""
numpy_stats.py
--------------
Numerical calculations using NumPy arrays.

A NumPy array is like a list of numbers, but much faster for maths,
and it lets us do a calculation on ALL numbers at once
(no loop needed). This is called "vectorised" calculation.
"""

import numpy as np

from src.utils import print_subtitle


def calculate_stats(values):
    """
    Take a list / column of numbers and return a dictionary with
    mean, median, minimum, maximum and standard deviation.
    """
    arr = np.array(values)  # convert to a NumPy array

    stats = {
        "Count": len(arr),
        "Mean": round(float(np.mean(arr)), 2),      # average
        "Median": round(float(np.median(arr)), 2),  # middle value
        "Minimum": float(np.min(arr)),              # smallest value
        "Maximum": float(np.max(arr)),              # largest value
        "Std Dev": round(float(np.std(arr)), 2),    # how spread out values are
    }
    return stats


def print_stats(title, values):
    """Calculate statistics and print them neatly."""
    stats = calculate_stats(values)
    print(f"\n{title}")
    for name, value in stats.items():
        print(f"   {name:<8}: {value:,}")


def student_numpy_analysis(students):
    """NumPy calculations on student marks and attendance."""
    print_subtitle("NumPy Analysis - Student Marks")

    # Make a 2D array: one row per student, one column per subject.
    marks = np.array(students[["math", "science", "english"]])
    print("Shape of marks array (rows, columns):", marks.shape)

    for subject in ["math", "science", "english"]:
        print_stats(f"{subject.title()} marks:", students[subject])

    # axis=1 means "across each row" -> total for every student.
    totals = np.sum(marks, axis=1)
    percentages = np.round(totals / 300 * 100, 2)
    print("\nTotal marks of first 5 students:", totals[:5])
    print("Percentage of first 5 students :", percentages[:5])

    # axis=0 means "down each column" -> average of every subject.
    subject_means = np.round(np.mean(marks, axis=0), 2)
    print("Average of Math, Science, English:", subject_means)

    # np.where(condition, value_if_true, value_if_false)
    results = np.where(np.min(marks, axis=1) >= 40, "Pass", "Fail")
    print("Pass count:", np.sum(results == "Pass"), "| Fail count:", np.sum(results == "Fail"))

    print_stats("Attendance (%):", students["attendance"])


def business_numpy_analysis(sales):
    """NumPy calculations on sales quantity and revenue."""
    print_subtitle("NumPy Analysis - Business Sales")

    print_stats("Revenue per order (Rs):", sales["revenue"])
    print_stats("Quantity per order:", sales["quantity"])

    revenue = np.array(sales["revenue"])
    print(f"\nTotal revenue       : Rs {np.sum(revenue):,}")
    # np.argmax gives the POSITION of the largest value.
    best = np.argmax(revenue)
    print(f"Biggest order       : {sales['order_id'][best]} "
          f"({sales['product'][best]}) = Rs {revenue[best]:,}")
    # Count orders above the average using a True/False array.
    above_avg = np.sum(revenue > np.mean(revenue))
    print(f"Orders above average: {above_avg} of {len(revenue)}")
