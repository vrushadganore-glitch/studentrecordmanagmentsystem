# Phase 3: Algorithm Development

This document provides step-by-step algorithms for every core operation in the **Student Record and Academic Management System**.

---

## 1. Algorithm: Main Menu & Exit System

```text
Step 1: Start
Step 2: Initialize an empty list called `students`
Step 3: Repeat Steps 4 to 6 in a continuous loop:
Step 4: Display the main menu options:
        1. Add Student Information
        2. Display Student Records
        3. Search Student Details
        4. Calculate Average Marks
        5. Display Grades
        6. Exit Application
Step 5: Read `choice` from the user
Step 6: Check `choice`:
        - If choice == "1": Call Add Student algorithm
        - Else if choice == "2": Call Display Records algorithm
        - Else if choice == "3": Call Search Student algorithm
        - Else if choice == "4": Call Average Marks Report algorithm
        - Else if choice == "5": Call Display Grades algorithm
        - Else if choice == "6": Print goodbye message and break out of the loop
        - Else: Print "Invalid choice. Please enter a number between 1 and 6."
Step 7: Stop
```

---

## 2. Algorithm: Adding Student Records

```text
Step 1: Start
Step 2: Prompt user for `roll_number` until a non-empty string is entered
Step 3: Search `students` list to check if `roll_number` already exists (case-insensitive)
Step 4: If duplicate is found:
        - Display "Error: Roll number already exists."
        - Return to Main Menu (Stop)
Step 5: Prompt user for `name` until a non-empty string is entered
Step 6: Prompt user for `department` until a non-empty string is entered
Step 7: Prompt user for `semester` until a valid integer between 1 and 8 is entered
Step 8: Prompt user for `num_subjects` until a valid integer >= 1 is entered
Step 9: Initialize an empty list `marks`
Step 10: For `i` from 1 to `num_subjects`:
         - Prompt user for Subject `i` mark until a valid number between 0 and 100 is entered
         - Append the mark to `marks`
Step 11: Prompt user for `attendance` until a valid number between 0 and 100 is entered
Step 12: Call `calculate_average(marks)` and store result in `average`
Step 13: Call `calculate_grade(average)` and store result in `grade`
Step 14: Set `attendance_status` = "Eligible" if `attendance >= 75.0` else "Low Attendance"
Step 15: Create a dictionary `student` containing:
         roll_number, name, department, semester, marks, attendance, average, grade, attendance_status
Step 16: Append `student` to `students` list
Step 17: Display "Student record added successfully!"
Step 18: Stop
```

---

## 3. Algorithm: Displaying Records

```text
Step 1: Start
Step 2: Check if `students` list is empty
Step 3: If `students` is empty:
        - Display "No student records found."
        - Return to Main Menu (Stop)
Step 4: Compute dynamic column width for the Marks column based on the longest marks list
Step 5: Display table header (Roll No, Name, Dept, Sem, Marks, Average, Grade, Attendance, Status)
Step 6: For each `student` dictionary in `students`:
        - Format the student's subject marks as a comma-separated string
        - Print roll_number, name, department, semester, marks, average, grade, attendance, and attendance_status
Step 7: Display total number of student records
Step 8: Stop
```

---

## 4. Algorithm: Searching Records

```text
Step 1: Start
Step 2: Check if `students` list is empty
Step 3: If `students` is empty:
        - Display "No student records available to search."
        - Return to Main Menu (Stop)
Step 4: Prompt user for `search_roll` (non-empty string)
Step 5: Set `found_student = None`
Step 6: For each `student` in `students`:
        - Compare `student["roll_number"].strip().lower()` with `search_roll.strip().lower()`
        - If they match:
            - Set `found_student = student`
            - Break loop
Step 7: If `found_student` is not None:
        - Display all details of `found_student` (Roll No, Name, Dept, Sem, Subject Count & Marks, Average, Grade, Attendance, Status)
Step 8: Else:
        - Display "Student record not found."
Step 9: Stop
```

---

## 5. Algorithm: Average Calculation

### 5A. Core Average Function (`calculate_average(marks)`)
```text
Step 1: Start
Step 2: Receive list `marks` containing N subject scores
Step 3: If `marks` is empty, return 0.0
Step 4: Set `total = 0`
Step 5: For each `mark` in `marks`:
        - Add `mark` to `total`
Step 6: Compute `average = total / length(marks)`
Step 7: Round `average` to 2 decimal places
Step 8: Return `average`
Step 9: Stop
```

### 5B. Menu Option: Calculate Average Marks Report
```text
Step 1: Start
Step 2: If `students` is empty:
        - Display "No student records found."
        - Return to Main Menu (Stop)
Step 3: Prompt user for `roll_input` (or press Enter to view all students)
Step 4: If `roll_input` is empty:
        - For each `student` in `students`:
            - Compute `num_subjects = length(student["marks"])`
            - Compute `max_total = num_subjects * 100`
            - Compute `total = sum(student["marks"])`
            - Compute `avg = calculate_average(student["marks"])`
            - Print Roll No, Name, Subjects Count, Total/Max Total, and Average
Step 5: Else:
        - Search for `roll_input` in `students`
        - If found:
            - Compute `num_subjects`, `max_total`, `total`, and `avg`, then display them for that student
        - Else:
            - Display "Student record not found."
Step 6: Stop
```

---

## 6. Algorithm: Grade Calculation

### 6A. Core Grade Function (`calculate_grade(average)`)
Uses the configurable `GRADE_SCALE` table (`[(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")]`):
```text
Step 1: Start
Step 2: Receive `average` marks
Step 3: For each `(threshold, grade)` pair in `GRADE_SCALE` (highest to lowest):
        - If `average >= threshold`:
            - Return `grade`
Step 4: Return "F" (if `average` is below the lowest threshold)
Step 5: Stop
```

### 6B. Menu Option: Display Grades Report
```text
Step 1: Start
Step 2: If `students` is empty:
        - Display "No student records found."
        - Return to Main Menu (Stop)
Step 3: Prompt user for `roll_input` (or press Enter to view all students)
Step 4: Display active configurable grade scale legend
Step 5: If `roll_input` is empty:
        - For each `student` in `students`:
            - Compute `grade = calculate_grade(student["average"])`
            - Print Roll No, Name, Average Marks, Grade, and Attendance Status
Step 6: Else:
        - Search for `roll_input` in `students`
        - If found:
            - Display Roll No, Name, Average Marks, Grade, and Attendance Status
        - Else:
            - Display "Student record not found."
Step 7: Stop
```
