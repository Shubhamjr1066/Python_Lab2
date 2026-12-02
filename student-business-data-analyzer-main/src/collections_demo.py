"""
collections_demo.py
-------------------
Shows how the four built-in Python collections are used on our data.

  List       -> ordered, changeable          e.g. [88, 72, 35]
  Tuple      -> ordered, cannot be changed   e.g. ("Aarav", 259)
  Dictionary -> key : value pairs            e.g. {"BCA": 5}
  Set        -> unique items only, no order  e.g. {"BCA", "BSc"}

These are done with plain Python (loops), NOT Pandas,
so we can see how the collections themselves work.
"""

from src.utils import print_subtitle


def list_demo(students):
    """LIST: store names and marks, then sort and slice them."""
    print_subtitle("1. LIST - ordered and changeable")

    # .tolist() converts a Pandas column into a normal Python list.
    names = students["name"].tolist()
    math_marks = students["math"].tolist()

    print("First 5 student names :", names[:5])  # slicing: items 0 to 4
    print("Math marks (list)     :", math_marks)
    print("Number of students    :", len(names))
    print("Highest math mark     :", max(math_marks))
    print("Lowest math mark      :", min(math_marks))

    # sorted() returns a NEW sorted list. reverse=True means high to low.
    print("Top 5 math marks      :", sorted(math_marks, reverse=True)[:5])

    # A list can be changed: here we add an item at the end.
    names_copy = names.copy()
    names_copy.append("New Student")
    print("After append(), last name is:", names_copy[-1])


def tuple_demo(students):
    """TUPLE: store each student as a fixed record (name, course, total)."""
    print_subtitle("2. TUPLE - ordered but cannot be changed")

    records = []  # a list that will hold tuples
    for _, row in students.iterrows():
        total = row["math"] + row["science"] + row["english"]
        record = (row["name"], row["course"], int(total))  # a tuple
        records.append(record)

    print("First 3 records:")
    for record in records[:3]:
        print("  ", record)

    # Tuple unpacking: put each item of the tuple into its own variable.
    name, course, total = records[0]
    print(f"Unpacked first record -> name={name}, course={course}, total={total}")

    # Sort the tuples by the 3rd item (index 2 = total), highest first.
    best = sorted(records, key=lambda r: r[2], reverse=True)[0]
    print("Best student (from tuples):", best)
    print("Tuples cannot be changed, so a record stays safe from accidental edits.")


def dictionary_demo(students, sales):
    """DICTIONARY: count and total things using key : value pairs."""
    print_subtitle("3. DICTIONARY - key : value pairs")

    # Count students in each course.
    course_count = {}
    for course in students["course"]:
        # .get(course, 0) returns 0 if the course is not a key yet.
        course_count[course] = course_count.get(course, 0) + 1
    print("Students per course :", course_count)

    # Total revenue for each category.
    category_revenue = {}
    for _, row in sales.iterrows():
        category = row["category"]
        category_revenue[category] = category_revenue.get(category, 0) + int(row["revenue"])
    print("Revenue per category:", category_revenue)

    # Look up a value using its key.
    print("Revenue of Electronics:", category_revenue["Electronics"])

    # Loop through keys and values together.
    print("Loop with .items():")
    for key, value in course_count.items():
        print(f"   {key} -> {value} students")


def set_demo(students, sales):
    """SET: find unique values and compare groups."""
    print_subtitle("4. SET - unique items only")

    courses = set(students["course"])
    regions = set(sales["region"])
    products = set(sales["product"])
    print("Unique courses :", sorted(courses))
    print("Unique regions :", sorted(regions))
    print("Unique products:", len(products), "->", sorted(products))

    # Build two sets of student names.
    good_math = set(students[students["math"] >= 75]["name"])
    good_attendance = set(students[students["attendance"] >= 90]["name"])

    # & = intersection (in BOTH sets)
    print("\nMath >= 75 AND attendance >= 90:", sorted(good_math & good_attendance))
    # - = difference (in first set but NOT in second)
    print("Math >= 75 but attendance < 90  :", sorted(good_math - good_attendance))
    # | = union (in EITHER set)
    print("Math >= 75 OR attendance >= 90  :", len(good_math | good_attendance), "students")


def run_collections_demo(students, sales):
    """Run all four demos one after another."""
    list_demo(students)
    tuple_demo(students)
    dictionary_demo(students, sales)
    set_demo(students, sales)
