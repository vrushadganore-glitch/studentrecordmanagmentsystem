# Phase 4: Flowchart Design

This document illustrates the control flow of the five required operations using Mermaid flowcharts.

---

## 1. Display Menu Flowchart

```mermaid
flowchart TD
    Start(["Start"]) --> Init["Initialize empty students list"]
    Init --> Menu["Display Menu Options 1 to 6"]
    Menu --> Input["Read user choice"]
    Input --> C1{"choice == 1?"}
    C1 -- "Yes" --> Op1["Call Add Student"] --> Menu
    C1 -- "No" --> C2{"choice == 2?"}
    C2 -- "Yes" --> Op2["Call Display Records"] --> Menu
    C2 -- "No" --> C3{"choice == 3?"}
    C3 -- "Yes" --> Op3["Call Search Student"] --> Menu
    C3 -- "No" --> C4{"choice == 4?"}
    C4 -- "Yes" --> Op4["Call Calculate Average Marks"] --> Menu
    C4 -- "No" --> C5{"choice == 5?"}
    C5 -- "Yes" --> Op5["Call Display Grades"] --> Menu
    C5 -- "No" --> C6{"choice == 6?"}
    C6 -- "Yes" --> ExitFlow["Go to Exit System"]
    C6 -- "No" --> Invalid["Display 'Invalid choice, try 1-6'"] --> Menu
    ExitFlow --> Stop(["End"])
```

---

## 2. Add Student Flowchart

```mermaid
flowchart TD
    Start(["Start Add Student"]) --> ReadRoll["Read non-empty Roll Number"]
    ReadRoll --> DupCheck{"Roll Number already exists?"}
    DupCheck -- "Yes" --> DupErr["Display 'Duplicate Roll Number' error"]
    DupErr --> EndNode(["Return to Menu"])
    DupCheck -- "No" --> ReadDetails["Read Name, Department, Semester (1-8), and Number of Subjects (>= 1)"]
    ReadDetails --> InitLoop["Set subject_index = 1, marks = empty list"]
    InitLoop --> LoopCond{"subject_index <= num_subjects?"}
    LoopCond -- "Yes" --> ReadMark["Read valid mark (0-100) for subject_index"]
    ReadMark --> AppendMark["Append mark to marks list; increment subject_index"]
    AppendMark --> LoopCond
    LoopCond -- "No" --> ReadAtt["Read valid Attendance percentage (0-100)"]
    ReadAtt --> Calc["Calculate Average Marks, Grade, and Attendance Status"]
    Calc --> Save["Create student dictionary and append to students list"]
    Save --> Success["Display 'Student record added successfully'"]
    Success --> EndNode
```

---

## 3. Search Student Flowchart

```mermaid
flowchart TD
    Start(["Start Search Student"]) --> EmptyCheck{"Is students list empty?"}
    EmptyCheck -- "Yes" --> EmptyMsg["Display 'No student records available'"]
    EmptyMsg --> EndNode(["Return to Menu"])
    EmptyCheck -- "No" --> ReadRoll["Read Roll Number to search"]
    ReadRoll --> InitSearch["Set index = 0, found = False"]
    InitSearch --> LoopCheck{"index < length of students?"}
    LoopCheck -- "No" --> FoundCheck{"Is found == True?"}
    LoopCheck -- "Yes" --> MatchCheck{"Roll matches students[index]?"}
    MatchCheck -- "Yes" --> DisplayStudent["Display full student details"]
    DisplayStudent --> SetFound["Set found = True"] --> EndNode
    MatchCheck -- "No" --> IncIndex["Increment index by 1"] --> LoopCheck
    FoundCheck -- "No" --> NotFound["Display 'Student record not found'"] --> EndNode
    FoundCheck -- "Yes" --> EndNode
```

---

## 4. Grade Calculation Flowchart

```mermaid
flowchart TD
    Start(["Start Calculate Grade(average)"]) --> G90{"average >= 90?"}
    G90 -- "Yes" --> RAp["Return 'A+'"] --> EndNode(["Return Grade"])
    G90 -- "No" --> G80{"average >= 80?"}
    G80 -- "Yes" --> RA["Return 'A'"] --> EndNode
    G80 -- "No" --> G70{"average >= 70?"}
    G70 -- "Yes" --> RB["Return 'B'"] --> EndNode
    G70 -- "No" --> G60{"average >= 60?"}
    G60 -- "Yes" --> RC["Return 'C'"] --> EndNode
    G60 -- "No" --> G50{"average >= 50?"}
    G50 -- "Yes" --> RD["Return 'D'"] --> EndNode
    G50 -- "No" --> RF["Return 'F'"] --> EndNode
```

---

## 5. Exit System Flowchart

```mermaid
flowchart TD
    Start(["User selects Option 6"]) --> ConfirmMsg["Display 'Thank you for using the Student Record System. Goodbye!'"]
    ConfirmMsg --> BreakLoop["Break out of main menu loop"]
    BreakLoop --> Stop(["Program Terminates"])
```
