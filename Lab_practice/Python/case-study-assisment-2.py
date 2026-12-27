'''
Q1. Create an Exam class with Exam ID and Subject Name as data members. (4)
Q2. Create an object and display exam details. (4)

Moderate (20 Marks)
Q3. Implement Getter and Setter methods for Marks. (4)
Q4. Create a method that calculates and displays the result (Pass/Fail) based on student marks. (4)
Q5. Create a School container class to manage multiple examination records. (4)
Q6. Raise and handle an exception for invalid marks entered by the user. (4)
Q7. Generate a Hall Ticket Number using the random module. (4)

'''
import random
class Exam:
        def __init__(self,exam_id,subject_name):
                self.exam_id=exam_id
                self.subject_name=subject_name
                
                
        def display_exam_detailes(self):
                print(f"Exam id: {self.exam_id} \n Subject Name:{self.subject_name}")
                
        
        def set_methods(self,marks):
                self.__marks=marks
                
        def get_methods(self):
                # return self.__marks
                print("Students marks:",self.__marks)
                
        #Q4. Create a method that calculates and displays the result (Pass/Fail) based on student marks. (4)
        
        def calculate_marks(self):
                try:                      
                        
                        if self.__marks>=35:
                                print("Student in Exam Pass!..")
                        else:
                                print("Student in Exam Fail!..")
                except Exception as e:
                        print("Invalid parameters: ",e)
                        
        # Q5. Create a School container class to manage multiple examination records. (4)
        
class School:
        def __init__(self,exam_id,python,dsa,networking,adbms):
                self.python=python
                self.dsa=dsa
                self.networking=networking
                self.adbms=adbms
                self.exam_id=exam_id
        
        def display_multiple_records(self):
                print(f'Exam Id:{self.exam_id} \n Python subject marks:{self.python} \n DSA subject marks:{self.dsa} \n Networking Marks:{self.networking} \n ADBMS subjects marks:{self.adbms} ')
                
       
         # Q6. Raise and handle an exception for invalid marks entered by the user
        
        def calculate_marks(self,marks):
                        try:                      
                                
                                if self.marks>=35:
                                        print("Student in Exam Pass!..")
                                else:
                                        print("Student in Exam Fail!..")
                        except Exception as e:
                                print("Invalid parameters: ",e)    
                                
        #Q7. Generate a Hall Ticket Number using the random module. (4)   
        
        def Random_module(self):
                hall_ticket=random.randint(1,100)
                print("Hall Ticket:",hall_ticket)
        
# constructor call      
e=Exam(101,'Python')
e.display_exam_detailes()

# getter and setter method call
e.set_methods(58)
e.get_methods()

# find student pass or fail
e.calculate_marks()

s=School(1,80,97,69,78)
s.display_multiple_records()

# raise exception 

s.calculate_marks('32')

# random modules
s.Random_module()

