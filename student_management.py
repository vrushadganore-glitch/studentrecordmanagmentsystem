"""Student Record and Academic Management System.

A beginner-friendly, menu-driven, console-based Python application for
managing student records, entering dynamic numbers of subjects, calculating
average marks, assigning grades using configurable thresholds, and tracking
attendance eligibility.
"""

# ---------------------------------------------------------------------------
# Configurable System Settings & Sample Grading Thresholds
# Adjust these constants to customize semester limits, attendance criteria,
# or grading thresholds without modifying the application logic.
# ---------------------------------------------------------------------------
MIN_SEMESTER = 1
MAX_SEMESTER = 8
MIN_SUBJECTS = 1
MIN_SCORE = 0.0
MAX_SCORE = 100.0
ATTENDANCE_THRESHOLD = 75.0

# Sample grading thresholds ordered from highest minimum average to lowest.
# Any average below the final threshold receives GRADE_DEFAULT ("F").
GRADE_SCALE = [
    (90.0, "A+"),
    (80.0, "A"),
    (70.0, "B"),
    (60.0, "C"),
    (50.0, "D"),
]
GRADE_DEFAULT = "F"


def get_non_empty_string(prompt):
    """Prompt the user repeatedly until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_valid_int(prompt, min_val, max_val=None):
    """Prompt for an integer >= min_val (and <= max_val when specified)."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if value < min_val or (max_val is not None and value > max_val):
            if max_val is not None:
                print(f"Please enter a value between {min_val} and {max_val}.")
            else:
                print(f"Please enter a whole number greater than or equal to {min_val}.")
            continue

        return value


def get_valid_float(prompt, min_val, max_val):
    """Prompt for a numeric value within [min_val, max_val], handling invalid input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        # Comparison returns False for NaN/Inf as well as out-of-range numbers.
        if min_val <= value <= max_val:
            return round(value, 2)
        print(f"Please enter a value between {min_val:g} and {max_val:g}.")


def calculate_average(marks):
    """Return the arithmetic mean of marks rounded to 2 decimal places."""
    if not marks:
        return 0.0
    total = sum(marks)
    return round(total / len(marks), 2)


def calculate_grade(average):
    """Return the letter grade based on the configured GRADE_SCALE thresholds."""
    for threshold, grade in GRADE_SCALE:
        if average >= threshold:
            return grade
    return GRADE_DEFAULT


def get_attendance_status(attendance):
    """Return attendance eligibility status based on ATTENDANCE_THRESHOLD."""
    if attendance >= ATTENDANCE_THRESHOLD:
        return "Eligible"
    return "Low Attendance"


def format_grade_legend():
    """Return a readable single-line summary of the active GRADE_SCALE."""
    parts = [f"{grade} (>={threshold:g})" for threshold, grade in GRADE_SCALE]
    lowest_threshold = GRADE_SCALE[-1][0] if GRADE_SCALE else 0
    parts.append(f"{GRADE_DEFAULT} (<{lowest_threshold:g})")
    return " | ".join(parts)


def find_student_by_roll(students, roll_number):
    """Search for a student dictionary by roll number (case-insensitive)."""
    target = roll_number.strip().lower()
    for student in students:
        if student["roll_number"].strip().lower() == target:
            return student
    return None


def select_students_for_report(students):
    """Return all students or a single matching student for report commands."""
    if not students:
        print("\nNo student records found. Please add a student first.")
        return []

    roll_input = input("Enter Roll Number (or press Enter to view all): ").strip()
    if not roll_input:
        return students

    student = find_student_by_roll(students, roll_input)
    if student is None:
        print(f"\nStudent with Roll Number '{roll_input}' was not found.")
        return []
    return [student]


def add_student(students):
    """Collect validated student details with dynamic subjects and store record."""
    print("\n--- Add New Student Record ---")
    roll_number = get_non_empty_string("Enter Roll Number: ")

    if find_student_by_roll(students, roll_number) is not None:
        print(f"Error: Roll Number '{roll_number}' already exists. Duplicate entries are not allowed.")
        return

    name = get_non_empty_string("Enter Student Name: ")
    department = get_non_empty_string("Enter Department (e.g., CSE, ECE, BCA): ")
    semester = get_valid_int(
        f"Enter Semester ({MIN_SEMESTER}-{MAX_SEMESTER}): ",
        MIN_SEMESTER,
        MAX_SEMESTER,
    )
    num_subjects = get_valid_int("Enter Number of Subjects: ", MIN_SUBJECTS)

    marks = []
    print(f"Enter marks for {num_subjects} subject(s) (0 to 100):")
    for subject_num in range(1, num_subjects + 1):
        mark = get_valid_float(
            f"  Subject {subject_num} Marks: ",
            MIN_SCORE,
            MAX_SCORE,
        )
        marks.append(mark)

    attendance = get_valid_float("Enter Attendance Percentage (0-100): ", MIN_SCORE, MAX_SCORE)

    average = calculate_average(marks)
    grade = calculate_grade(average)
    attendance_status = get_attendance_status(attendance)

    student = {
        "roll_number": roll_number,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
        "average": average,
        "grade": grade,
        "attendance_status": attendance_status,
    }

    students.append(student)
    print(f"\nStudent record for '{name}' (Roll No: {roll_number}) added successfully!")


def print_student_card(student):
    """Display complete details of a single student in a readable card format."""
    marks_text = ", ".join(f"S{i}: {mark:g}" for i, mark in enumerate(student["marks"], start=1))
    print("\n------------------------------------------")
    print(f"Roll Number       : {student['roll_number']}")
    print(f"Student Name      : {student['name']}")
    print(f"Department        : {student['department']}")
    print(f"Semester          : {student['semester']}")
    print(f"Total Subjects    : {len(student['marks'])}")
    print(f"Subject Marks     : {marks_text}")
    print(f"Average Marks     : {student['average']:.2f}")
    print(f"Grade             : {student['grade']}")
    print(f"Attendance        : {student['attendance']:.2f}% ({student['attendance_status']})")
    print("------------------------------------------")


def display_all_students(students):
    """Display all stored student records in a dynamically sized table."""
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return

    marks_strings = [", ".join(f"{m:g}" for m in s["marks"]) for s in students]
    marks_width = max(12, max(len(ms) for ms in marks_strings) + 2)

    header = (
        f"{'Roll No':<10} {'Name':<18} {'Dept':<8} {'Sem':<4} "
        f"{'Marks':<{marks_width}} {'Avg':<7} {'Grade':<6} {'Att %':<7} {'Status'}"
    )
    print("=" * len(header))
    print(header)
    print("-" * len(header))

    for student, marks_str in zip(students, marks_strings):
        print(
            f"{student['roll_number']:<10} "
            f"{student['name'][:17]:<18} "
            f"{student['department'][:7]:<8} "
            f"{student['semester']:<4} "
            f"{marks_str:<{marks_width}} "
            f"{student['average']:<7.2f} "
            f"{student['grade']:<6} "
            f"{student['attendance']:<7.2f} "
            f"{student['attendance_status']}"
        )

    print("=" * len(header))
    print(f"Total Students: {len(students)}")


def search_student(students):
    """Search for a student by Roll Number and display their details."""
    print("\n--- Search Student Details ---")
    if not students:
        print("No student records available to search.")
        return

    roll_number = get_non_empty_string("Enter Roll Number to search: ")
    student = find_student_by_roll(students, roll_number)

    if student is None:
        print(f"Student record with Roll Number '{roll_number}' not found.")
    else:
        print_student_card(student)


def display_average_marks(students):
    """Display total and average marks for one or all students."""
    print("\n--- Average Marks Calculation ---")
    selected = select_students_for_report(students)
    if not selected:
        return

    print(f"\n{'Roll No':<10} {'Name':<18} {'Subjects':<10} {'Total':<14} {'Average'}")
    print("-" * 64)
    for student in selected:
        num_subjects = len(student["marks"])
        max_total = num_subjects * MAX_SCORE
        total = round(sum(student["marks"]), 2)
        total_str = f"{total:g}/{max_total:g}"
        average = calculate_average(student["marks"])
        print(
            f"{student['roll_number']:<10} "
            f"{student['name'][:17]:<18} "
            f"{num_subjects:<10} "
            f"{total_str:<14} "
            f"{average:.2f}"
        )


def display_grades(students):
    """Display grades and attendance eligibility for one or all students."""
    print("\n--- Student Grade Report ---")
    selected = select_students_for_report(students)
    if not selected:
        return

    print(f"\nGrade Scale: {format_grade_legend()}")
    print(f"\n{'Roll No':<10} {'Name':<18} {'Average':<9} {'Grade':<7} {'Attendance Status'}")
    print("-" * 65)
    for student in selected:
        grade = calculate_grade(student["average"])
        print(
            f"{student['roll_number']:<10} "
            f"{student['name'][:17]:<18} "
            f"{student['average']:<9.2f} "
            f"{grade:<7} "
            f"{student['attendance_status']}"
        )


def display_menu():
    """Print the main application menu."""
    print("\n==============================================")
    print(" Student Record & Academic Management System ")
    print("==============================================")
    print("1. Add Student Information")
    print("2. Display Student Records")
    print("3. Search Student Details")
    print("4. Calculate Average Marks")
    print("5. Display Grades")
    print("6. Exit Application")
    print("==============================================")


def main():
    """Run the main menu-driven loop of the application."""
    students = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_average_marks(students)
        elif choice == "5":
            display_grades(students)
        elif choice == "6":
            print("\nThank you for using the Student Record and Academic Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please select a number between 1 and 6.")


if __name__ == "__main__":
    main()
