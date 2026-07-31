"""
=========================================================
SmartTimetableAI
Main Program
Version : 1.0
=========================================================
"""

from config import *
from excel_reader import read_excel


def banner():
    print("=" * 60)
    print(APP_NAME)
    print("Version :", VERSION)
    print("=" * 60)
    print("College      :", COLLEGE_NAME)
    print("Department   :", DEPARTMENT)
    print("Academic Year:", ACADEMIC_YEAR)
    print("=" * 60)


def show_settings():
    print("\nProject Configuration")
    print("-" * 40)
    print("Template Folder :", TEMPLATE_FOLDER)
    print("Output Folder   :", OUTPUT_FOLDER)
    print("Working Days    :", WORKING_DAYS)
    print("Hours Per Day   :", HOURS_PER_DAY)
    print("Break After     :", BREAK_AFTER)
    print("Break Duration  :", BREAK_DURATION, "Minutes")
    print("Faculty Max/Day :", MAX_HOURS_PER_DAY)
    print("Faculty Max/Week:", MAX_HOURS_PER_WEEK)


def load_excel_files():

    print("\nLoading Excel Templates...")
    print("-" * 40)

    excel_files = [
        "settings.xlsx",
        "faculty.xlsx",
        "subjects.xlsx",
        "classes.xlsx",
        "classrooms.xlsx",
        "rules.xlsx"
    ]

    loaded = 0

    for file in excel_files:

        result = read_excel(file)

        if result is not None:
            loaded += 1

    print("-" * 40)
    print(f"Loaded {loaded} / {len(excel_files)} Excel Files")


def main():

    banner()

    show_settings()

    print("\nInitializing SmartTimetableAI...")
    print("✔ Configuration Loaded")
    print("✔ Data Models Ready")

    load_excel_files()

    print("\n✔ Excel Reader Completed")
    print("✔ System Ready")

    print("\nNext Module : validator.py")


if __name__ == "__main__":
    main()