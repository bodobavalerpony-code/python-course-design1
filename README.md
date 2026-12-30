# Student Management System 

**Author:** Bodoba III Adjaboule Satougle Valerpony Evrard(李德)  
**File:** `student_management_system.py`

## 1. Overview

The **Student Management System V10.0** is a simple, menu-driven console application written in Python. It allows users to manage a list of student records in memory. Each student record consists of a **name**, **gender**, and **phone number**. Users can add, delete, modify, and view student information through an interactive text-based interface.

## 2. Features

- **Add Student Information:** Prompt the user for a student's name, gender (M/F), and phone number, then append the record to the in-memory list.
- **Delete Student Information:** Remove a student record by its 1-based ID number.
- **Edit Student Information:** Update the name, gender, and phone number of an existing student record by ID.
- **Query All Student Information:** Display all student records in a formatted table with column alignment.
- **Exit System:** Confirm before exiting the program.
- **Input Validation:** Handles invalid menu choices, invalid IDs, and empty lists gracefully.

## 3. Prerequisites
- Python 3.x (standard library only; no external packages required).

## 4. How to Run

1. Save the code to a file named `student_management_system.py`.
2. Open a terminal or command prompt.
3. Run the script:

```bash
python3 student_management_system.py
