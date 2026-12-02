"""
utils.py
--------
Small helper functions used by every other file.
Keeping them here avoids writing the same code again and again.
"""


def print_title(title):
    """Print a big title with a line of '=' above and below it."""
    line = "=" * 60
    print("\n" + line)
    print(title.center(60))
    print(line)


def print_subtitle(title):
    """Print a smaller heading with a line of '-' under it."""
    print("\n" + title)
    print("-" * len(title))


def get_number(prompt, min_value, max_value):
    """
    Ask the user for a whole number between min_value and max_value.
    Keeps asking until the user types a valid number.
    """
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            number = int(text)
            if min_value <= number <= max_value:
                return number
        print(f"Please enter a number from {min_value} to {max_value}.")


def pause():
    """Wait for the user to press Enter before showing the menu again."""
    input("\nPress Enter to continue...")
