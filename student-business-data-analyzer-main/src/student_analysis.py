"""
student_analysis.py
-------------------
Analyses the Student dataset with Pandas:
results, pass/fail, toppers, course-wise grouping, attendance,
filtering, sorting and frequency analysis.
"""

from src.utils import print_subtitle

SUBJECTS = ["math", "science", "english"]
PASS_MARK = 40          # minimum marks needed in EACH subject
LOW_ATTENDANCE = 75     # below this attendance % is "low"


def get_grade(average):
    """Return a grade letter for an average mark."""
    if average >= 90:
        return "A+"
    elif average >= 75:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 40:
        return "C"
    else:
        return "F"


def add_results(students):
    """
    Add new columns: total, average, result (Pass/Fail) and grade.
    Returns a NEW DataFrame so the original stays unchanged.
    """
    df = students.copy()
    df["total"] = df[SUBJECTS].sum(axis=1)               # add marks across the row
    df["average"] = df[SUBJECTS].mean(axis=1).round(2)

    # Pass only if the LOWEST subject mark is at least PASS_MARK.
    df["result"] = df[SUBJECTS].min(axis=1).apply(
        lambda lowest: "Pass" if lowest >= PASS_MARK else "Fail"
    )
    # Fail always gets grade F; otherwise grade depends on the average.
    df["grade"] = df["average"].apply(get_grade)
    df.loc[df["result"] == "Fail", "grade"] = "F"
    return df


def subject_summary(df):
    """Average, highest and lowest mark for each subject."""
    print_subtitle("Subject-wise Summary")
    # .agg() runs several calculations at once.
    summary = df[SUBJECTS].agg(["mean", "max", "min"]).round(2)
    summary.index = ["Average", "Highest", "Lowest"]
    print(summary.to_string())
    return summary


def pass_fail_analysis(df):
    """Count pass/fail and list the failed students."""
    print_subtitle("Pass / Fail Analysis")
    counts = df["result"].value_counts()
    pass_count = counts.get("Pass", 0)
    fail_count = counts.get("Fail", 0)
    print(f"Passed: {pass_count}   Failed: {fail_count}   "
          f"Pass rate: {pass_count / len(df) * 100:.1f}%")

    # Filtering: keep only rows where result is "Fail".
    failed = df[df["result"] == "Fail"]
    print("\nFailed students (scored below 40 in at least one subject):")
    print(failed[["student_id", "name", "course"] + SUBJECTS].to_string(index=False))
    return counts


def top_students(df, n=5):
    """Sort by total marks (highest first) and show the top n students."""
    print_subtitle(f"Top {n} Students (Toppers)")
    toppers = df.sort_values("total", ascending=False).head(n)
    print(toppers[["name", "course", "total", "average", "grade"]].to_string(index=False))
    return toppers


def course_toppers(df):
    """Find the best student in each course."""
    print_subtitle("Topper of Each Course")
    # idxmax() gives the row label of the highest total in each group.
    best_rows = df.groupby("course")["total"].idxmax()
    result = df.loc[best_rows, ["course", "name", "total", "average"]]
    print(result.to_string(index=False))
    return result


def course_analysis(df):
    """Group students by course and summarise each group."""
    print_subtitle("Course-wise Analysis")
    grouped = df.groupby("course").agg(
        students=("student_id", "count"),
        avg_marks=("average", "mean"),
        avg_attendance=("attendance", "mean"),
        passed=("result", lambda r: (r == "Pass").sum()),
    ).round(2)
    grouped = grouped.sort_values("avg_marks", ascending=False)
    print(grouped.to_string())
    return grouped


def attendance_analysis(df):
    """Show attendance summary and students with low attendance."""
    print_subtitle("Attendance Analysis")
    print(f"Average attendance: {df['attendance'].mean():.2f}%")

    low = df[df["attendance"] < LOW_ATTENDANCE].sort_values("attendance")
    print(f"\nStudents below {LOW_ATTENDANCE}% attendance ({len(low)}):")
    print(low[["name", "course", "attendance", "result"]].to_string(index=False))

    # Does attendance relate to marks? Compare average marks of both groups.
    good = df[df["attendance"] >= LOW_ATTENDANCE]
    print(f"\nAverage marks with attendance >= {LOW_ATTENDANCE}%: {good['average'].mean():.2f}")
    print(f"Average marks with attendance <  {LOW_ATTENDANCE}%: {low['average'].mean():.2f}")
    return low


def frequency_analysis(df):
    """Count how often each value appears (value_counts)."""
    print_subtitle("Frequency Analysis")
    print("Students per course:")
    print(df["course"].value_counts().to_string())
    print("\nStudents per gender:")
    print(df["gender"].value_counts().to_string())
    print("\nGrade distribution:")
    grade_order = ["A+", "A", "B", "C", "F"]
    print(df["grade"].value_counts().reindex(grade_order, fill_value=0).to_string())


def filter_by_course(df, course):
    """Show only the students of one course."""
    print_subtitle(f"Students in {course}")
    filtered = df[df["course"] == course]
    print(filtered[["name"] + SUBJECTS + ["average", "result"]].to_string(index=False))
    return filtered


def sort_students(df, column, ascending):
    """Sort all students by any column."""
    order = "lowest first" if ascending else "highest first"
    print_subtitle(f"Students sorted by {column} ({order})")
    sorted_df = df.sort_values(column, ascending=ascending)
    print(sorted_df[["name", "course", column]].to_string(index=False))
    return sorted_df
