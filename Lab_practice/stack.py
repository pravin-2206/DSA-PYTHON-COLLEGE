
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:

    def __init__(self):
        self.top = None

    # 1. Push operation
    def push(self, value):
        node = Node(value)
        node.next = self.top
        self.top = node
        # print(value, "inserted into Stack")

    # 2. Pop operation
    def pop(self):
        if self.is_empty():
            print("Stack is Empty")
            return None

        top_element = self.top
        self.top = top_element.next

        print(top_element.data, "deleted from Stack")
        return top_element.data

    # 3. Peek operation
    def peek(self):
        if self.is_empty():
            print("Stack is Empty")
            return None

        return self.top.data

    # 4. Check Stack is Empty
    def is_empty(self):
        return self.top is None

    # 5. Size operation
    def size(self):
        count = 0
        curr = self.top

        while curr is not None:
            count += 1
            curr = curr.next

        return count

    # 6. Display all elements
    def display(self):
        if self.is_empty():
            print("Stack is Empty")
            return

        curr = self.top

        print("Stack Elements (Top to Bottom):")

        while curr is not None:
            print(curr.data)
            curr = curr.next


# Main program
s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.push(40)

print("\nTop Element:", s.peek())

print("Stack Size:", s.size())

print("\nDisplay Stack:")
s.display()

print("\nPop Operation:")
s.pop()

print("\nStack Size:", s.size())

print("Is Stack Empty:", s.is_empty())

print("\nFinal Stack:")
s.display()
