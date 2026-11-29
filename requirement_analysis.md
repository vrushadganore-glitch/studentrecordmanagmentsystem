# Phase 2: Requirement Analysis

## 1. Overview
Requirement analysis defines **what** the Student Record and Academic Management System must do (Functional Requirements) and **how well** it should perform (Non-Functional Requirements), along with system boundaries and configurable assumptions.

---

## 2. Functional Requirements

### FR-1: Add Student Information
- The system shall allow the user to add a new student record through guided console prompts.
- The system shall collect: Roll Number, Student Name, Department, Semester (`1`–`8`), Number of Subjects (`>= 1`), Marks for each subject (`0`–`100`), and Attendance percentage (`0`–`100`).
- The system shall reject empty text inputs and out-of-range or non-numeric numbers.
- The system shall check for duplicate Roll Numbers (case-insensitive) and prevent adding a student if the Roll Number already exists.
- Upon valid entry, the system shall automatically compute Average Marks, Grade, and Attendance Status, store the record, and display a confirmation message.

### FR-2: Display Student Records
- The system shall display all stored student records in a neatly formatted table on the console.
- Each displayed record shall include Roll Number, Name, Department, Semester, Subject Marks, Average Marks, Grade, Attendance %, and Attendance Status.
- If no records exist, the system shall inform the user with a clear message instead of crashing or showing an empty table.

### FR-3: Search Student Details
- The system shall allow the user to search for a specific student by entering their Roll Number.
- Search matching shall ignore leading/trailing spaces and letter casing (e.g., `cs101` matches `CS101`).
- If found, the system shall display the student's complete academic profile.
- If not found (or if no records exist), the system shall display a friendly `"Student record not found"` message.

### FR-4: Calculate Average Marks
- The system shall calculate the average marks for any dynamic number of subjects $N \ge 1$ using:
  $$\text{Average} = \frac{\text{Sum of Subject Marks}}{N}$$
- From the menu, the user shall be able to view calculated total marks (out of $N \times 100$) and average marks for a specific student (by Roll Number) or for all students.

### FR-5: Display Grades
- The system shall determine each student's grade (`A+`, `A`, `B`, `C`, `D`, or `F`) from their average marks using the configurable `GRADE_SCALE` thresholds.
- From the menu, the user shall be able to view a grade summary for a specific student or all students, along with the active grading scale reference.

### FR-6: Exit Application
- The system shall provide a menu option to exit the program safely.
- When selected, the system shall print a closing message and terminate the main loop cleanly.

---

## 3. Non-Functional Requirements

| Requirement | Description | How It Is Achieved |
| :--- | :--- | :--- |
| **Simplicity** | Easy for a beginner student to read, maintain, and explain in a viva. | Clean functions, meaningful variable names, basic Python lists/dictionaries, and clear comments. |
| **Ease of Use** | Straightforward navigation for first-time console users. | Numbered menu (`1`–`6`), clear input prompts showing valid ranges, and dynamically sized formatted tables. |
| **Accuracy** | Calculations and grade classifications must always be mathematically correct. | Centralized `calculate_average()` and `calculate_grade()` functions with boundary-tested conditions. |
| **Reliability** | Invalid input must never crash the application. | `try/except` validation loops for numeric fields, empty-string checks, duplicate roll checks, and empty-list guards. |

---

## 4. System Scope & Configurable Assumptions
- **Interface:** Console-based (Command Line Interface) only. No GUI or web interface.
- **Storage:** In-memory storage during the active session using a Python `list` of `dict` objects (records reset when the program exits).
- **Number of Subjects:** Entered dynamically per student (`>= 1` subject, `0` to `100` marks each).
- **Grade Thresholds (Configurable Sample):** Stored in `GRADE_SCALE` (`A+ >= 90`, `A >= 80`, `B >= 70`, `C >= 60`, `D >= 50`, `F < 50`) so thresholds can be customized easily.
- **Semester Range (Configurable):** `MIN_SEMESTER = 1` to `MAX_SEMESTER = 8`.
- **Attendance Status (Configurable):** `ATTENDANCE_THRESHOLD = 75.0` (`Eligible` if `>= 75%`, otherwise `Low Attendance`).
- **Target Environment:** Python 3.x standard library only (no third-party packages required).
