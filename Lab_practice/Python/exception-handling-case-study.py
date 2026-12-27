'''Problem Statement:

Create a Python program to manage student examination marks. The program should accept student marks from the user and calculate the result (Pass/Fail).

The program must handle the following exceptions:
1. If the user enters marks greater than 100, raise a ValueError.
2. If the user enters negative marks, raise a ValueError.
3. If the user enters characters instead of numbers, handle a ValueError.
4. If marks are 35 or above, display PASS; otherwise, display FAIL.'''

class Exam:
    def __init__(self, name):
        self.name = name
        self.__marks = 0

    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def calculate_result(self):
        if self.__marks >= 35:
            print("Result: PASS")
        else:
            print("Result: FAIL")


# Object creation
e = Exam("Pravin")

try:
    marks = int(input("Enter student marks: "))

    e.set_marks(marks)

    print("Student Name:", e.name)
    print("Student Marks:", e.get_marks())

    e.calculate_result()

except ValueError as error:
    print("Invalid Input:", error)

finally:
    print("Examination process completed.")
                