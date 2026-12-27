
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Single:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def Insert_at_first(self, data):
        node = Node(data)

        node.next = self.head
        self.head = node

    # Insert at end
    def append(self, data):
        node = Node(data)

        if self.head is None:
            self.head = node
            return

        curr = self.head

        while curr.next is not None:
            curr = curr.next

        curr.next = node

    # Insert at specific position (0-based)
    def Insert_at_position(self, data, pos):
        if pos < 0:
            print("Invalid Position")
            return

        if pos == 0:
            self.Insert_at_first(data)
            return

        node = Node(data)
        curr = self.head

        for i in range(pos - 1):
            if curr is None:
                print("Invalid Position")
                return
            curr = curr.next

        if curr is None:
            print("Invalid Position")
            return

        node.next = curr.next
        curr.next = node

    # Delete first node
    def Delete_at_first(self):
        if self.head is None:
            print("List is Empty")
            return

        self.head = self.head.next

    # Delete last node
    def Delete_at_end(self):
        if self.head is None:
            print("List is Empty")
            return

        if self.head.next is None:
            self.head = None
            return

        curr = self.head

        while curr.next.next is not None:
            curr = curr.next

        curr.next = None

    # Delete at specific position (0-based)
    def Delete_at_position(self, pos):
        if pos < 0 or self.head is None:
            print("Invalid Position or Empty List")
            return

        if pos == 0:
            self.Delete_at_first()
            return

        curr = self.head

        for i in range(pos - 1):
            if curr.next is None:
                print("Invalid Position")
                return
            curr = curr.next

        if curr.next is None:
            print("Invalid Position")
            return

        curr.next = curr.next.next

    # Search an element
    def Search(self, key):
        curr = self.head
        pos = 0

        while curr is not None:
            if curr.data == key:
                print("Element Found at Position:", pos)
                return

            curr = curr.next
            pos += 1

        print("Element Not Found")

    # Count nodes
    def Count(self):
        curr = self.head
        count = 0

        while curr is not None:
            count += 1
            curr = curr.next

        print("Total Nodes:", count)

    # Reverse linked list
    def Reverse(self):
        prev = None
        curr = self.head

        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev

    # Display linked list
    def display(self):
        if self.head is None:
            print("List is Empty")
            return

        curr = self.head

        while curr is not None:
            print(curr.data, end=" -> ")
            curr = curr.next

        print("None")


# Main program
s = Single()

s.append(11)
s.append(12)
s.append(13)

print("Original List:")
s.display()

s.Insert_at_first(10)
s.Insert_at_position(99, 2)

print("After Insertion:")
s.display()

s.Delete_at_first()
s.Delete_at_end()

print("After Deletion:")
s.display()

s.Search(12)
s.Count()

s.Reverse()

print("Reversed List:")
s.display()
