class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
print("Create Linked List ")
l1 = Node(10)
l2 = Node(20)
l3 = Node(30)

l1.next = l2
l2.next = l3

head = l1

print(head.data)
print(head.next.data)
print(head.next.next.data)

print("Traverse and Print Linked List")
def traverse(head):
    curr = head
    while curr != None:
        print(curr.data, end=" ")
        curr = curr.next
traverse(head)


# 3. Insert Node at Specific Position
def insert(head, data, pos):
    newNode = Node(data)

    if pos == 1:
        newNode.next = head
        return newNode

    curr = head
    for i in range(pos - 2):
        if curr == None:
            print("Invalid position")
            return head
        curr = curr.next

    if curr == None:
        print("Invalid position")
        return head

    newNode.next = curr.next
    curr.next = newNode
    return head


print("Find Middle Node")
def middleNode(head):
    slow = head
    fast = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

    if slow != None:
        print("Middle node:", slow.data)
    else:
        print("List is empty")


print("Delete Node at Specific Position")
def deleteNode(head, pos):
    if head == None:
        print("List is empty")
        return head

    if pos < 1:
        print("Invalid position")
        return head

    if pos == 1:
        return head.next

    curr = head
    for i in range(pos - 2):
        if curr.next == None:
            print("Invalid position")
            return head
        curr = curr.next

    if curr.next == None:
        print("Invalid position")
        return head

    curr.next = curr.next.next
    return head


print("Reverse Linked List")
def reverseList(head):
    prev = None
    curr = head

    while curr != None:
        nextNode = curr.next
        curr.next = prev
        prev = curr
        curr = nextNode

    return prev


print("Sum of Every Two Consecutive Nodes")
def consecutiveSum(head):
    curr = head

    while curr != None and curr.next != None:
        total = curr.data + curr.next.data
        print(curr.data, "+", curr.next.data, "=", total)
        curr = curr.next


# Main Program
print("Original Linked List:")
traverse(head)
print()
print()

print("\nInsert at specific position")
head = insert(head, 50, 2)
traverse(head)

print()
print()
print("\nMiddle Node:")
middleNode(head)

print("\nDelete node at specific position")
head = deleteNode(head, 2)
traverse(head)

print()
print()
print("\nReverse Linked List:")
head = reverseList(head)
traverse(head)

print()

print()
print("\nSum of consecutive nodes:")
consecutiveSum(head)