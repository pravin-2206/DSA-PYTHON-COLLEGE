
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element
    def enqueue(self, data):
        newNode = Node(data)

        if self.rear is None:
            self.front = newNode
            self.rear = newNode
        else:
            self.rear.next = newNode
            self.rear = newNode

    # Delete element
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return None

        temp = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return temp.data

    # Check empty
    def isempty(self):
        return self.front is None

    # Find size
    def Size(self):
        count = 0
        curr = self.front

        while curr:
            count += 1
            curr = curr.next

        return count

    # Display queue
    def print(self):
        curr = self.front

        if curr is None:
            print("Queue is Empty")
            return

        while curr:
            print(curr.data, end=" ")
            curr = curr.next

    # View front element
    def peek(self):
        if self.front is None:
            return None

        return self.front.data


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Queue:")
q.print()

print("\nFront Element:", q.peek())

print("Deleted Element:", q.dequeue())

print("After Dequeue:")
q.print()

print("\nSize:", q.Size())
print("Is Empty:", q.isempty())
