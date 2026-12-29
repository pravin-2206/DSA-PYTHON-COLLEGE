# n=int(input("How many elements? "))
# arr=[]
# for i  in range(n):
#     arr.append(int(input("Enter element: ")))
# print("Array: ",arr)
# key=int(input("Element element to search: "))
# for i in range(n):
#     if arr[i]==key:
#         print("Element found at position: ",i+1)
#         break
# else:
#     print("Element not found!")
    
    
    
    
n=int(input("How many elements are inserted in array:"))
arr=[]
for i in range(n):
        arr.append(int(input("Enter the Numbers:")))
print("Array",arr)

key=int(input("Which Elements finds in array:"))

for j in range(n):
        if arr[j]==key:
                print("Elements are Found at Position:",j+1)
                break
        else:print("Not Found")
        break