# Phase 5: Pseudocode Development

This document contains structured pseudocode for all major operations before implementing the Python application.

---

## 1. Configuration Constants and Helper Functions

```text
CONSTANT MIN_SEMESTER = 1
CONSTANT MAX_SEMESTER = 8
CONSTANT MIN_SUBJECTS = 1
CONSTANT MIN_SCORE = 0.0
CONSTANT MAX_SCORE = 100.0
CONSTANT ATTENDANCE_THRESHOLD = 75.0

// Configurable sample grade thresholds (highest to lowest)
CONSTANT GRADE_SCALE = [
    (90.0, "A+"),
    (80.0, "A"),
    (70.0, "B"),
    (60.0, "C"),
    (50.0, "D")
]

FUNCTION find_student_by_roll(students, roll_number):
    target <- TRIM(LOWERCASE(roll_number))
    FOR EACH student IN students DO
        IF TRIM(LOWERCASE(student.roll_number)) == target THEN
            RETURN student
        END IF
    END FOR
    RETURN NULL
END FUNCTION

FUNCTION get_attendance_status(attendance):
    IF attendance >= ATTENDANCE_THRESHOLD THEN
        RETURN "Eligible"
    ELSE
        RETURN "Low Attendance"
    END IF
END FUNCTION
```

---

## 2. Average and Grade Calculation

```text
FUNCTION calculate_average(marks):
    IF LENGTH(marks) == 0 THEN
        RETURN 0.0
    END IF

    total <- 0
    FOR EACH mark IN marks DO
        total <- total + mark
    END FOR
    average <- ROUND(total / LENGTH(marks), 2)
    RETURN average
END FUNCTION

FUNCTION calculate_grade(average):
    FOR EACH (threshold, grade) IN GRADE_SCALE DO
        IF average >= threshold THEN
            RETURN grade
        END IF
    END FOR
    RETURN "F"
END FUNCTION
```

---

## 3. Add Student Record

```text
PROCEDURE add_student(students):
    roll_number <- get_non_empty_string("Enter Roll Number: ")

    IF find_student_by_roll(students, roll_number) != NULL THEN
        PRINT "Error: A student with this Roll Number already exists."
        RETURN
    END IF

    name <- get_non_empty_string("Enter Student Name: ")
    department <- get_non_empty_string("Enter Department: ")
    semester <- get_valid_int("Enter Semester (1-8): ", MIN_SEMESTER, MAX_SEMESTER)
    num_subjects <- get_valid_int("Enter Number of Subjects: ", MIN_SUBJECTS)

    marks <- EMPTY LIST
    FOR i FROM 1 TO num_subjects DO
        mark <- get_valid_float("Enter marks for Subject " + i + " (0-100): ", MIN_SCORE, MAX_SCORE)
        APPEND mark TO marks
    END FOR

    attendance <- get_valid_float("Enter Attendance Percentage (0-100): ", MIN_SCORE, MAX_SCORE)

    average <- calculate_average(marks)
    grade <- calculate_grade(average)
    attendance_status <- get_attendance_status(attendance)

    student <- DICTIONARY {
        "roll_number": roll_number,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
        "average": average,
        "grade": grade,
        "attendance_status": attendance_status
    }

    APPEND student TO students
    PRINT "Student record added successfully!"
END PROCEDURE
```

---

## 4. Display Student Records

```text
PROCEDURE display_all_students(students):
    IF LENGTH(students) == 0 THEN
        PRINT "No student records found."
        RETURN
    END IF

    marks_width <- MAX(12, longest formatted marks string length + 2)
    PRINT TABLE HEADER (Roll No, Name, Dept, Sem, Marks, Average, Grade, Attendance, Status)
    FOR EACH student IN students DO
        PRINT student.roll_number, student.name, student.department,
              student.semester, student.marks, student.average,
              student.grade, student.attendance, student.attendance_status
    END FOR
    PRINT "Total Records: " + LENGTH(students)
END PROCEDURE
```

---

## 5. Search Student Details

```text
PROCEDURE search_student(students):
    IF LENGTH(students) == 0 THEN
        PRINT "No student records available to search."
        RETURN
    END IF

    roll_number <- get_non_empty_string("Enter Roll Number to search: ")
    student <- find_student_by_roll(students, roll_number)

    IF student == NULL THEN
        PRINT "Student record not found."
    ELSE
        PRINT student details (Roll No, Name, Dept, Sem, Subject Count, Subject Marks, Average, Grade, Attendance, Status)
    END IF
END PROCEDURE
```

---

## 6. Calculate Average Marks (Menu Action)

```text
PROCEDURE display_average_marks(students):
    IF LENGTH(students) == 0 THEN
        PRINT "No student records found."
        RETURN
    END IF

    roll_input <- TRIM(READ_INPUT("Enter Roll Number (or press Enter for all): "))

    IF roll_input == "" THEN
        selected <- students
    ELSE
        student <- find_student_by_roll(students, roll_input)
        IF student == NULL THEN
            PRINT "Student record not found."
            RETURN
        END IF
        selected <- [student]
    END IF

    FOR EACH student IN selected DO
        num_subjects <- LENGTH(student.marks)
        max_total <- num_subjects * MAX_SCORE
        total <- SUM(student.marks)
        avg <- calculate_average(student.marks)
        PRINT student.roll_number, student.name, num_subjects, total, max_total, avg
    END FOR
END PROCEDURE
```

---

## 7. Display Grades (Menu Action)

```text
PROCEDURE display_grades(students):
    IF LENGTH(students) == 0 THEN
        PRINT "No student records found."
        RETURN
    END IF

    roll_input <- TRIM(READ_INPUT("Enter Roll Number (or press Enter for all): "))

    IF roll_input == "" THEN
        selected <- students
    ELSE
        student <- find_student_by_roll(students, roll_input)
        IF student == NULL THEN
            PRINT "Student record not found."
            RETURN
        END IF
        selected <- [student]
    END IF

    PRINT active GRADE_SCALE legend
    FOR EACH student IN selected DO
        grade <- calculate_grade(student.average)
        PRINT student.roll_number, student.name, student.average, grade, student.attendance_status
    END FOR
END PROCEDURE
```

---

## 8. Main Program Loop & Exit

```text
PROCEDURE main():
    students <- EMPTY LIST

    WHILE TRUE DO
        PRINT MENU (1 to 6)
        choice <- TRIM(READ_INPUT("Enter your choice (1-6): "))

        IF choice == "1" THEN
            CALL add_student(students)
        ELSE IF choice == "2" THEN
            CALL display_all_students(students)
        ELSE IF choice == "3" THEN
            CALL search_student(students)
        ELSE IF choice == "4" THEN
            CALL display_average_marks(students)
        ELSE IF choice == "5" THEN
            CALL display_grades(students)
        ELSE IF choice == "6" THEN
            PRINT "Thank you for using the Student Record and Academic Management System. Goodbye!"
            BREAK
        ELSE
            PRINT "Invalid choice! Please select a number between 1 and 6."
        END IF
    END WHILE
END PROCEDURE

CALL main()
```
