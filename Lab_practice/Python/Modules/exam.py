'''Case Study: Student Examination Management Using Modules
Problem Statement:

Create a Python program using modules to manage student examination details.

The program should:
1. Create a module named exam.py.
2. Define functions to accept student details.
3. Calculate total marks and percentage.
4. Calculate Pass/Fail result.
5. Import the module into another Python file.
6. Display student examination details.'''

# exam.py

def student_details(name, roll_no):
    print("Student Name:", name)
    print("Roll Number:", roll_no)


def calculate_total(m1, m2, m3):
    total = m1 + m2 + m3
    return total


def calculate_percentage(total):
    percentage = total / 3
    return percentage


def calculate_result(percentage):
    if percentage >= 35:
        print("Result: PASS")
    else:
        print("Result: FAIL")
                
