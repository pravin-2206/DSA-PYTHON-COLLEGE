# '''
# Q1. Create an Exam class with Exam ID and Subject Name as data members. (4)
# Q2. Create an object and display exam details. (4)

# Moderate (20 Marks)
# Q3. Implement Getter and Setter methods for Marks. (4)
# Q4. Create a method that calculates and displays the result (Pass/Fail) based on student marks. (4)
# Q5. Create a School container class to manage multiple examination records. (4)
# Q6. Raise and handle an exception for invalid marks entered by the user. (4)
# Q7. Generate a Hall Ticket Number using the random module. (4)

# '''
# import random
# class Exam:
#         def __init__(self,exam_id,subject_name):
#                 self.exam_id=exam_id
#                 self.subject_name=subject_name
                
                
#         def display_exam_detailes(self):
#                 print(f"Exam id: {self.exam_id} \n Subject Name:{self.subject_name}")
                
        
#         def set_methods(self,marks):
#                 self.__marks=marks
                
#         def get_methods(self):
#                 # return self.__marks
#                 print("Students marks:",self.__marks)
                
#         #Q4. Create a method that calculates and displays the result (Pass/Fail) based on student marks. (4)
        
#         def calculate_marks(self):
#                 try:                      
                        
#                         if self.__marks>=35:
#                                 print("Student in Exam Pass!..")
#                         else:
#                                 print("Student in Exam Fail!..")
#                 except Exception as e:
#                         print("Invalid parameters: ",e)
                        
#         # Q5. Create a School container class to manage multiple examination records. (4)
        
# class School:
#         def __init__(self,exam_id,python,dsa,networking,adbms):
#                 self.python=python
#                 self.dsa=dsa
#                 self.networking=networking
#                 self.adbms=adbms
#                 self.exam_id=exam_id
        
#         def display_multiple_records(self):
#                 print(f'Exam Id:{self.exam_id} \n Python subject marks:{self.python} \n DSA subject marks:{self.dsa} \n Networking Marks:{self.networking} \n ADBMS subjects marks:{self.adbms} ')
                
       
#          # Q6. Raise and handle an exception for invalid marks entered by the user
        
#         def calculate_marks(self,marks):
#                         try:                      
                                
#                                 if self.marks>=35:
#                                         print("Student in Exam Pass!..")
#                                 else:
#                                         print("Student in Exam Fail!..")
#                         except Exception as e:
#                                 print("Invalid parameters: ",e)    
                                
#         #Q7. Generate a Hall Ticket Number using the random module. (4)   
        
#         def Random_module(self):
#                 hall_ticket=random.randint(1,100)
#                 print("Hall Ticket:",hall_ticket)
        
# # constructor call      
# e=Exam(101,'Python')
# e.display_exam_detailes()

# # getter and setter method call
# e.set_methods(58)
# e.get_methods()

# # find student pass or fail
# e.calculate_marks()

# s=School(1,80,97,69,78)
# s.display_multiple_records()

# # raise exception 

# s.calculate_marks('32')

# # random modules
# s.Random_module()


import random

# Q1. Create Exam class
class Exam:
    def __init__(self, exam_id, subject_name):
        self.exam_id = exam_id
        self.subject_name = subject_name
        self.__marks = 0

    # Q2. Display exam details
    def display_exam_details(self):
        print("Exam ID:", self.exam_id)
        print("Subject Name:", self.subject_name)

    # Q3. Setter method
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Q4. Calculate Pass/Fail
    def calculate_result(self):
        if self.__marks >= 35:
            print("Student is PASS")
        else:
            print("Student is FAIL")


# Q5. School container class
class School:
    def __init__(self):
        self.exams = []

    def add_exam(self, exam):
        self.exams.append(exam)

    def display_records(self):
        for exam in self.exams:
            exam.display_exam_details()
            print("Marks:", exam.get_marks())
            exam.calculate_result()
            print("------------------")

    # Q7. Generate Hall Ticket
    def generate_hall_ticket(self):
        ticket = random.randint(10000, 99999)
        print("Hall Ticket Number:", ticket)


# Object creation
e1 = Exam(101, "Python")
e2 = Exam(102, "DSA")

# Display exam details
e1.display_exam_details()

# Q3. Getter and Setter
try:
    e1.set_marks(58)
    print("Student Marks:", e1.get_marks())

    # Q4. Result
    e1.calculate_result()

except ValueError as e:
    print("Error:", e)

# Q5. Multiple examination records
s = School()
s.add_exam(e1)
s.add_exam(e2)

# Q6. Exception handling
try:
    e2.set_marks(120)
except ValueError as e:
    print("Invalid Marks:", e)

# Display all records
s.display_records()

# Q7. Hall Ticket
s.generate_hall_ticket()