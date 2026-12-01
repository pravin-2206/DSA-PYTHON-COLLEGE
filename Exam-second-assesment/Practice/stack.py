class Node:
        def __init__(self,data):
                self.data=data
                self.next=None

class Stack:
        def __init__(self):
                self.top=None
                
        def push(self,data):
                node=Node(data)
                
                node.next=self.top
                self.top=node
                
        def pop(self):
                if self.top is None:
                        print("Stack is empty")
                        return None
                else:
                        top_element=self.top
                        self.top=top_element.next
                        return top_element
                
        def isempty(self):
                return self.top is None
                
        def Size(self):
                len=0
                curr=self.top
                while curr:
                        curr=curr.next
                        len+=1
                return len
        
        def print(self):
                curr=self.top
                while curr:
                        print(curr.data)
                        curr=curr.next
                        
        def peek(self):
                if self.top is None:
                        return None
                return self.top.data
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.print()

print()
print()
print("Top Element:",s.peek())
print("Pop element:",s.pop().data)
print("Size of stack:",s.Size())
print("Stack is empty:",s.isempty())
                