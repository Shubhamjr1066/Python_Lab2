"""
main.py
-------
Entry point of the Student & Business Data Analyzer.
Run this file to start the menu-driven application:

    python main.py
"""

from src.utils import print_title, get_number, pause
from src.data_loader import load_students, load_business, show_dataset_info
from src.collections_demo import run_collections_demo
from src.numpy_stats import student_numpy_analysis, business_numpy_analysis
from src import student_analysis as sa
from src import business_analysis as ba
from src.report_generator import build_student_report, build_business_report, save_report
from src.charts import make_charts, STUDENT_CHARTS, BUSINESS_CHARTS


def choose_from_list(title, options):
    """Show numbered options and return the one the user picks."""
    print(f"\n{title}")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    choice = get_number("Your choice: ", 1, len(options))
    return options[choice - 1]


def student_menu(students):
    """Sub-menu for all student analyses."""
    while True:
        print_title("STUDENT ANALYSIS")
        print("  1. Subject-wise summary")
        print("  2. Pass / Fail analysis")
        print("  3. Top 5 students (toppers)")
        print("  4. Topper of each course")
        print("  5. Course-wise analysis (grouping)")
        print("  6. Attendance analysis")
        print("  7. Frequency analysis")
        print("  8. Filter students by course")
        print("  9. Sort students by a column")
        print("  0. Back to main menu")
        choice = get_number("Enter your choice: ", 0, 9)

        if choice == 0:
            break
        elif choice == 1:
            sa.subject_summary(students)
        elif choice == 2:
            sa.pass_fail_analysis(students)
        elif choice == 3:
            sa.top_students(students, 5)
        elif choice == 4:
            sa.course_toppers(students)
        elif choice == 5:
            sa.course_analysis(students)
        elif choice == 6:
            sa.attendance_analysis(students)
        elif choice == 7:
            sa.frequency_analysis(students)
        elif choice == 8:
            course = choose_from_list("Choose a course:", sorted(students["course"].unique()))
            sa.filter_by_course(students, course)
        elif choice == 9:
            column = choose_from_list("Sort by:", ["total", "average", "math", "science",
                                                   "english", "attendance"])
            order = choose_from_list("Order:", ["Highest first", "Lowest first"])
            sa.sort_students(students, column, ascending=(order == "Lowest first"))
        pause()


def business_menu(sales):
    """Sub-menu for all business analyses."""
    while True:
        print_title("BUSINESS ANALYSIS")
        print("  1. Sales overview")
        print("  2. Revenue by category")
        print("  3. Revenue by region")
        print("  4. Product performance")
        print("  5. Monthly sales trend")
        print("  6. Category x Region table")
        print("  7. Frequency analysis")
        print("  8. High-value orders")
        print("  9. Filter orders (by region / category / product)")
        print(" 10. Sort orders by a column")
        print("  0. Back to main menu")
        choice = get_number("Enter your choice: ", 0, 10)

        if choice == 0:
            break
        elif choice == 1:
            ba.sales_overview(sales)
        elif choice == 2:
            ba.revenue_by_category(sales)
        elif choice == 3:
            ba.revenue_by_region(sales)
        elif choice == 4:
            ba.product_analysis(sales)
        elif choice == 5:
            ba.monthly_sales(sales)
        elif choice == 6:
            ba.category_region_table(sales)
        elif choice == 7:
            ba.frequency_analysis(sales)
        elif choice == 8:
            ba.high_value_orders(sales)
        elif choice == 9:
            column = choose_from_list("Filter by:", ["region", "category", "product"])
            value = choose_from_list(f"Choose {column}:", sorted(sales[column].unique()))
            ba.filter_sales(sales, column, value)
        elif choice == 10:
            column = choose_from_list("Sort by:", ["revenue", "quantity", "unit_price"])
            order = choose_from_list("Order:", ["Highest first", "Lowest first"])
            ba.sort_sales(sales, column, ascending=(order == "Lowest first"))
        pause()


def generate_reports(students, sales):
    """Create both summary reports, save them and print them."""
    student_text = build_student_report(students)
    business_text = build_business_report(sales)
    student_path = save_report(student_text, "student_report.txt")
    business_path = save_report(business_text, "business_report.txt")
    print(student_text)
    print()
    print(business_text)
    print("\nReports saved to:")
    print("  ", student_path)
    print("  ", business_path)


def charts_menu(students, sales):
    """Sub-menu for Matplotlib charts."""
    while True:
        print_title("CHARTS (Matplotlib)")
        print("  1. Show student charts")
        print("  2. Show business charts")
        print("  3. Save all charts to the 'charts' folder (no display)")
        print("  0. Back to main menu")
        choice = get_number("Enter your choice: ", 0, 3)

        if choice == 0:
            break
        elif choice == 1:
            make_charts(STUDENT_CHARTS, students, show=True)
        elif choice == 2:
            make_charts(BUSINESS_CHARTS, sales, show=True)
        elif choice == 3:
            make_charts(STUDENT_CHARTS, students, show=False)
            make_charts(BUSINESS_CHARTS, sales, show=False)
        pause()


def main():
    """Load data once, then show the main menu until the user exits."""
    students = sa.add_results(load_students())  # adds total, average, result, grade
    sales = load_business()                     # adds revenue, month

    while True:
        print_title("STUDENT & BUSINESS DATA ANALYZER")
        print("  1. View datasets")
        print("  2. Python Collections demo (List, Tuple, Dict, Set)")
        print("  3. NumPy statistics")
        print("  4. Student analysis")
        print("  5. Business analysis")
        print("  6. Generate summary reports")
        print("  7. Charts (Matplotlib)")
        print("  0. Exit")
        choice = get_number("Enter your choice: ", 0, 7)

        if choice == 0:
            print("\nThank you for using the Data Analyzer. Goodbye!")
            break
        elif choice == 1:
            show_dataset_info(students, "Student")
            show_dataset_info(sales, "Business")
            pause()
        elif choice == 2:
            run_collections_demo(students, sales)
            pause()
        elif choice == 3:
            student_numpy_analysis(students)
            business_numpy_analysis(sales)
            pause()
        elif choice == 4:
            student_menu(students)
        elif choice == 5:
            business_menu(sales)
        elif choice == 6:
            generate_reports(students, sales)
            pause()
        elif choice == 7:
            charts_menu(students, sales)


# This block runs only when the file is run directly (not when imported).
if __name__ == "__main__":
    main()
