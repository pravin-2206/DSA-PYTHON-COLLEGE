# import threading
# import time

# def task1():
#     for i in range(5):
#         print("Thread 1:", i)
#         time.sleep(1)

# def task2():
#     for i in range(5,10):
#         print("Thread 2:", i)
#         time.sleep(1)

# t1 = threading.Thread(target=task1)
# t2 = threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Main thread completed")

import threading

def student(name):
    print("Student Name:", name)

t1 = threading.Thread(target=student, args=("Pravin",))

t1.start()
t1.join()