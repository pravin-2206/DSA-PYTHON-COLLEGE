
class Node:
    def __init__(self, function_id, function_name):
        self.function_id = function_id
        self.function_name = function_name
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push function
    def push(self, function_id, function_name):
        node = Node(function_id, function_name)
        node.next = self.top
        self.top = node
        print(function_name, "called")

    # Check empty stack
    def Is_empty(self):
        if self.top is None:
            print("Stack is Empty")
            return True
        return False

    # Display top function
    def Peek(self):
        if self.top is None:
            print("No function is executing")
        else:
            print("Currently Executing:",
                  self.top.function_name)

    # Display stack
    def display(self):
        if self.top is None:
            print("Stack is Empty")
            return

        curr = self.top
        while curr is not None:
            print(curr.function_id, "-", curr.function_name)
            curr = curr.next

    # Pop function
    def pop(self):
        if self.top is None:
            print("Stack is Empty")
            return

        elements = self.top
        self.top = elements.next
        print(elements.function_name, "completed")

    # Count functions
    def Count_of_numbers(self):
        count = 0
        curr = self.top

        while curr is not None:
            count += 1
            curr = curr.next

        print("Count of functions:", count)


# Main program
s = Stack()

# Nested function calls
s.push(1, "main()")
s.push(2, "function_A()")
s.push(3, "function_B()")
s.push(4, "function_C()")

print("\nFunction Call Stack:")
s.display()

print("\nCurrently Executing:")
s.Peek()

print("\nDelete completed functions:")
s.pop()
s.pop()

print("\nUpdated Function Call Stack:")
s.display()

s.Count_of_numbers()

print("\nCurrently Executing:")
s.Peek()

s.pop()
s.pop()

print("\nFinal Stack:")
s.display()
s.Is_empty()
