# Phase 7: Program Testing & Verification Report

## 1. Testing Methodology
This testing report documents the structured verification of [`student_management.py`](student_management.py) through:

1. **Dry-Run Testing:** Manually tracing sample inputs step by step through the algorithms, pseudocode, and Python functions.
2. **Logical Testing:** Checking core logic including dynamic subject count collection, average computation (`sum(marks) / len(marks)`), configurable `GRADE_SCALE` lookup, attendance eligibility, and case-insensitive duplicate prevention.
3. **Boundary Testing:** Tracing exact edge values for semester (`1`, `8`), subject count (`1`), marks (`0`, `100`), grade cutoffs (`90.0`, `89.99`, `80.0`, `79.99`, `70.0`, `69.99`, `60.0`, `59.99`, `50.0`, `49.99`, `0.0`), and attendance (`75.0`, `74.99`).
4. **Static Error Review & Correction:** Reviewing table width calculations and total-marks formulas when supporting a dynamic number of subjects per student.
5. **Output Verification Plan:** Providing exact test cases with inputs and expected outputs for verification when running the application locally.

> **Note:** In accordance with the instruction not to execute the updated Python program automatically, the test cases below reflect dry-run and code-inspection verification of the final dynamic-subject implementation. You can run `python student_management.py` locally to confirm interactive console outputs and capture screenshots in `screenshots/`.

---

## 2. Dry-Run Trace Example (Dynamic Subjects)

**Sample Input:**
- Roll Number: `CS101`
- Name: `Aarav Sharma`
- Department: `CSE`
- Semester: `3`
- Number of Subjects: `4`
- Marks: `[95, 90, 88, 91]`
- Attendance: `85`

**Step-by-Step Trace:**
1. `find_student_by_roll(students, "CS101")` -> `None` (no duplicate).
2. `get_valid_int("Enter Number of Subjects: ", MIN_SUBJECTS)` -> `4` (`4 >= 1`).
3. Loop runs `subject_num = 1..4`, collecting `[95.0, 90.0, 88.0, 91.0]`.
4. `sum(marks)` = `95 + 90 + 88 + 91` = `364.0`.
5. `calculate_average(marks)` = `round(364.0 / 4, 2)` = `91.0`.
6. `calculate_grade(91.0)`: checks `(90.0, "A+")` -> `91.0 >= 90.0` is `True` -> `"A+"`.
7. `get_attendance_status(85.0)`: `85.0 >= 75.0` is `True` -> `"Eligible"`.
8. Record dictionary is appended to `students`.

---

## 3. Code Review & Error Correction Log

| Potential Issue Identified | Cause | Preventive Fix in Code |
| :--- | :--- | :--- |
| Fixed max-total calculation (`5 * 100`) would be inaccurate when students have different subject counts | Using a constant subject count in `display_average_marks()` | Computed `num_subjects = len(student["marks"])` and `max_total = num_subjects * MAX_SCORE` per student |
| Fixed `Marks` column width could overflow when a user enters many subjects | Static format width in `display_all_students()` | Calculated `marks_width = max(12, max(len(ms) for ms in marks_strings) + 2)` dynamically from stored records |
| Non-finite floats (`nan`, `inf`) or invalid text crashing numeric prompts | Unchecked `float(raw)` conversion | Wrapped conversion in `try / except ValueError` and validated with `min_val <= value <= max_val` |
| Duplicate roll numbers differing only by whitespace or case (e.g., `"cs101 "` vs `"CS101"`) | Exact string comparison | Normalized both strings with `.strip().lower()` in `find_student_by_roll()` |

---

## 4. Test Cases Matrix (Dry-Run, Logical & Boundary Cases)

| Test ID | Category | Inputs | Expected Output / Behavior | Dry-Run / Trace Result |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Empty State | Select Options `2`, `3`, `4`, or `5` when `students == []` | Friendly message (`No student records found.` / `No student records available to search.`) and return to menu | Guard `if not students:` returns early without error |
| **TC-02** | Menu Validation | Enter `"9"` or `"abc"` at Main Menu | Print `Invalid choice! Please select a number between 1 and 6.` and re-display menu | `else:` branch prints message and loop repeats |
| **TC-03** | Text & Semester Validation | Empty roll `""`, empty name `""`, semester `"0"`, `"9"`, `"two"` | Reject empty strings; reject semesters outside `1–8` or non-integers; re-prompt until valid | `get_non_empty_string()` and `get_valid_int(..., 1, 8)` loop until valid |
| **TC-04** | Dynamic Subject Count | Number of subjects: `"0"`, `"-1"`, `"abc"`, then `"3"` | Reject `< 1` and non-integers; accept `3` and prompt for 3 subject marks | `get_valid_int(..., MIN_SUBJECTS)` enforces `value >= 1` and loops `range(1, 4)` |
| **TC-05** | Marks & Attendance Validation | Marks `"-5"`, `"105"`, `"xyz"`, then `80, 90, 85`; Attendance `"101"`, then `"82"` | Reject out-of-range (`< 0` or `> 100`) and non-numeric values; compute `Average = 85.00`, `Grade = A`, `Status = Eligible` | `get_valid_float(..., 0.0, 100.0)` validates each score; `calculate_average` -> `85.0`, `calculate_grade` -> `"A"` |
| **TC-06** | Duplicate Roll Prevention | Add Roll Number `"CS101"`, then try adding `"cs101"` or `" CS101 "` | Print `Error: Roll Number 'cs101' already exists. Duplicate entries are not allowed.` and abort add | `find_student_by_roll()` matches normalized strings and returns early |
| **TC-07** | Grade Boundary Testing | Averages: `100`, `90`, `89.99`, `80`, `79.99`, `70`, `69.99`, `60`, `59.99`, `50`, `49.99`, `0` | Expected grades: `A+`, `A+`, `A`, `A`, `B`, `B`, `C`, `C`, `D`, `D`, `F`, `F` | Ordered `>=` checks against `GRADE_SCALE` match exact boundary cutoffs |
| **TC-08** | Attendance Boundary Testing | Attendance values: `100.0`, `75.0`, `74.99`, `0.0` | `Eligible`, `Eligible`, `Low Attendance`, `Low Attendance` | `attendance >= 75.0` returns `"Eligible"`, else `"Low Attendance"` |
| **TC-09** | Mixed Subject Counts Display | Student A (`3` subjects) and Student B (`6` subjects); select Option `2` | Formatted table adjusts `Marks` column width cleanly and shows `Total Students: 2` | `marks_width` adapts to longest marks string |
| **TC-10** | Search Student | Option `3`: search `"cs101"` (found), then `"999"` (not found) | First displays full student card (including `Total Subjects`); second displays not-found message | `find_student_by_roll()` locates match case-insensitively or prints not-found |
| **TC-11** | Average Marks Report | Option `4`: blank input (all students) for 3-subject (`255/300`) and 4-subject (`364/400`) records | Displays per-student subject count, `total/max_total`, and average (`85.00`, `91.00`) | `max_total = len(student["marks"]) * MAX_SCORE` computes correct denominator per student |
| **TC-12** | Grade Report | Option `5`: blank input (all) and specific Roll Number | Prints active `Grade Scale` legend plus `Average`, `Grade`, and `Attendance Status` | `format_grade_legend()` and `calculate_grade()` output consistent results |
| **TC-13** | Exit System | Option `6` | Prints goodbye message and terminates loop cleanly | `break` exits `while True:` in `main()` |
