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

# main.py

import exam

name = input("Enter Student Name: ")
roll_no = int(input("Enter Roll Number: "))

m1 = int(input("Enter Python Marks: "))
m2 = int(input("Enter DSA Marks: "))
m3 = int(input("Enter Java Marks: "))

# Display student details
exam.student_details(name, roll_no)

# Calculate total
total = exam.calculate_total(m1, m2, m3)
print("Total Marks:", total)

# Calculate percentage
percentage = exam.calculate_percentage(total)
print("Percentage:", percentage)

# Calculate result
exam.calculate_result(percentage)