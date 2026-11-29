# Student Record and Academic Management System

**Course / Theme:** Computational Thinking and Basic Programming  
**Language:** Python 3 (Console-Based Application)

---

## 1. Project Overview
The **Student Record and Academic Management System** is a beginner-friendly, menu-driven Python console application built using a structured software development methodology (Problem Understanding, Requirement Analysis, Algorithm Design, Flowcharts, Pseudocode, Implementation, Testing, and Documentation).

It enables users to manage student academic records in memory during a session, enter the number of subjects dynamically per student, prevent duplicate roll numbers, validate all inputs, compute average marks, assign letter grades using clearly documented configurable thresholds, and track attendance eligibility.

---

## 2. Features
- **Add Student Information:** Collects Roll Number (unique, case-insensitive check), Name, Department, Semester (`1–8`), dynamic Number of Subjects (`>= 1`), Marks (`0–100` per subject), and Attendance (`0–100%`).
- **Display Student Records:** Shows all stored student records in a clean, dynamically sized console table.
- **Search Student Details:** Finds and displays a student's complete academic card by Roll Number.
- **Calculate Average Marks:** Displays subject count, total marks, and average marks for a specific student or all students.
- **Display Grades:** Displays letter grades and attendance eligibility status (`Eligible` for `>= 75%`, `Low Attendance` for `< 75%`) along with the active grading scale.
- **Robust Input Validation:** Handles empty inputs, non-numeric entries, out-of-range values, and invalid menu selections without crashing.

---

## 3. Configurable Sample Grading Scale & Rules

The grading thresholds and attendance cutoff are defined as configurable constants at the top of [`student_management.py`](student_management.py):

| Average Marks | Grade |
| :--- | :---: |
| `90.00 – 100.00` | `A+` |
| `80.00 – 89.99` | `A` |
| `70.00 – 79.99` | `B` |
| `60.00 – 69.99` | `C` |
| `50.00 – 59.99` | `D` |
| `Below 50.00` | `F` |

- **Number of Subjects:** Entered dynamically per student (`>= 1` subject, `0–100` marks each).
- **Attendance Status:** `Eligible` (`>= 75%`) or `Low Attendance` (`< 75%`), tracked separately without modifying the academic letter grade.

---

## 4. Project Structure

| File / Folder | Purpose |
| :--- | :--- |
| [`problem_statement.md`](problem_statement.md) | Phase 1: Problem statement, objectives, student fields, and configurable grade rules |
| [`requirement_analysis.md`](requirement_analysis.md) | Phase 2: Functional and non-functional requirements, scope, and assumptions |
| [`algorithms.md`](algorithms.md) | Phase 3: Step-by-step algorithms for all system operations |
| [`flowcharts.md`](flowcharts.md) | Phase 4: Mermaid flowcharts for menu, add, search, grade calculation, and exit |
| [`pseudocode.md`](pseudocode.md) | Phase 5: Structured pseudocode for all modules and helpers |
| [`student_management.py`](student_management.py) | Phase 6: Menu-driven, console-based Python application |
| [`testing_report.md`](testing_report.md) | Phase 7: Dry-run trace, error prevention review, and boundary/logical test cases |
| [`learning_reflection.md`](learning_reflection.md) | Phase 8: Reflection on computational thinking and Python concepts learned |
| [`screenshots/`](screenshots/) | Folder to store terminal execution screenshots for assignment submission |
| [`.gitignore`](.gitignore) | Ignores Python cache, virtual environments, and OS clutter for GitHub |

---

## 5. Setup & How to Run

### Prerequisites
- Python 3.x installed on your system (uses only Python's standard library—no extra packages or installation needed).

### Run the Application
```bash
python student_management.py
```

---

## 6. Sample Menu Preview

```text
==============================================
 Student Record & Academic Management System 
==============================================
1. Add Student Information
2. Display Student Records
3. Search Student Details
4. Calculate Average Marks
5. Display Grades
6. Exit Application
==============================================
Enter your choice (1-6):
```

---

## 7. Quick Viva Guide
- **Data Storage:** Uses a Python `list` (`students`) where each element is a `dict` representing one student.
- **Dynamic Subjects:** `add_student()` reads `num_subjects` (`>= 1`) and loops `range(1, num_subjects + 1)` to store marks in `student["marks"]`.
- **Duplicate Check:** `find_student_by_roll()` trims spaces and compares lowercase roll numbers so `cs101` and `CS101` cannot be added twice.
- **Validation:** `get_valid_int()` and `get_valid_float()` use `while True` loops with `try / except ValueError` and range checks.
- **Configurability:** Updating `GRADE_SCALE` or `ATTENDANCE_THRESHOLD` at the top of `student_management.py` updates grading and eligibility rules across the whole app.
