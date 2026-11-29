# Phase 1: Problem Understanding & Problem Statement

## Project Title
**Student Record and Academic Management System – Computational Thinking and Basic Programming**

---

## 1. Background
In colleges and universities, faculty members and academic coordinators regularly manage student academic details such as personal identifiers, department information, semester enrollment, subject marks, attendance percentages, and final grades.

When handled manually on paper or scattered spreadsheets, managing student records leads to common problems:
- Duplicate entries for the same student roll number
- Calculation mistakes when computing average marks and grades across varying numbers of subjects
- Slow manual searching when looking up an individual student's record
- Difficulty tracking whether a student meets the minimum attendance requirement

To solve these problems at an introductory programming level, we need a simple, reliable, console-based Python application that applies computational thinking concepts—decomposition, pattern recognition, abstraction, and algorithmic design.

---

## 2. Problem Statement
Design and develop a beginner-friendly, menu-driven, console-based **Student Record and Academic Management System** in Python that enables a user to store, view, and search student academic records in memory during a session. The system must allow the user to enter the number of subjects dynamically for each student, prevent duplicate roll numbers, validate all user inputs, accurately compute average marks, assign letter grades using clearly documented configurable sample thresholds, track attendance eligibility, and present results in a clean, readable terminal format.

---

## 3. Objectives
1. Apply structured software development steps (Problem Understanding -> Requirement Analysis -> Algorithms -> Flowcharts -> Pseudocode -> Implementation -> Testing -> Documentation).
2. Store and organize student records cleanly using Python lists and dictionaries.
3. Support a dynamic number of subjects per student and automate average marks and grade calculation to eliminate manual arithmetic errors.
4. Ensure data integrity by validating inputs and rejecting duplicate roll numbers.
5. Keep the codebase modular, configurable, readable, and easy to explain in a college viva.

---

## 4. Student Information Identified

Each student record in the system stores and processes the following fields:

| Field | Data Type | Description & Rules |
| :--- | :--- | :--- |
| **Roll Number** | String (`str`) | Unique student identifier (supports numeric or alphanumeric values like `101` or `CS101`). Cannot be empty or duplicated. |
| **Student Name** | String (`str`) | Full name of the student. Cannot be empty. |
| **Department** | String (`str`) | Academic department name (e.g., `CSE`, `ECE`, `BCA`). Cannot be empty. |
| **Semester** | Integer (`int`) | Current semester number, validated between `1` and `8`. |
| **Subject Marks** | List of Floats (`list[float]`) | Marks obtained across a **dynamically entered number of subjects** (`>= 1`), with each mark validated between `0` and `100`. |
| **Attendance** | Float (`float`) | Attendance percentage validated between `0` and `100`. Used to determine attendance status: `Eligible` (`>= 75%`) or `Low Attendance` (`< 75%`). |
| **Average Marks** | Float (`float`) | Arithmetic mean of the entered subject marks, rounded to 2 decimal places. |
| **Grade** | String (`str`) | Letter grade calculated automatically from the student's average marks. |

---

## 5. Configurable Sample Grade Thresholds

Because the assignment does not fix a single grading policy, the system uses the following **configurable sample thresholds** defined in `GRADE_SCALE` at the top of `student_management.py` (which can be adjusted easily without changing program logic):

| Average Marks Range | Grade | Performance Description |
| :--- | :---: | :--- |
| `90.00` to `100.00` | **A+** | Outstanding |
| `80.00` to `89.99` | **A** | Excellent |
| `70.00` to `79.99` | **B** | Very Good |
| `60.00` to `69.99` | **C** | Good |
| `50.00` to `59.99` | **D** | Pass |
| Below `50.00` | **F** | Fail |

> **Attendance Note:** Attendance (`0%`–`100%`) is tracked and displayed alongside a configurable eligibility threshold (`ATTENDANCE_THRESHOLD = 75.0%`: `Eligible` for `>= 75%`, `Low Attendance` for `< 75%`), without altering the academic letter grade.
