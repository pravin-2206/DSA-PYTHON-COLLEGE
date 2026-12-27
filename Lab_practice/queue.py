
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element
    def Enqueue(self, data):
        node = Node(data)

        if self.front is None:
            self.front = node
            self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    # Delete element
    def Dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return

        elements = self.front
        self.front = elements.next

        if self.front is None:
            self.rear = None

        print("Deleted Element:", elements.data)

    # Check empty
    def Is_empty(self):
        if self.front is None:
            print("Queue is Empty")
            return True
        return False

    # Display front element
    def Peek(self):
        if self.front is None:
            print("Queue is Empty")
        else:
            print("Front Element:", self.front.data)

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        curr = self.front

        while curr is not None:
            print(curr.data, end=" ")
            curr = curr.next

        print()

    # Count elements
    def Count_of_numbers(self):
        count = 0
        curr = self.front

        while curr is not None:
            count += 1
            curr = curr.next

        print("Count of Elements:", count)


# Main program
q = Queue()

q.Is_empty()

q.Enqueue(10)
q.Enqueue(20)
q.Enqueue(30)
q.Enqueue(40)

print("Elements of Queue:")
q.display()

q.Count_of_numbers()

print("Delete Elements:")
q.Dequeue()

print("Updated Queue:")
q.display()

print("Top Element:")
q.Peek()
