class Node:
        def __init__(self,data):
                self.data=data
                self.next=None
                
class SingleList:
        def __init__(self):
                self.head=None
                
        def insert(self,data):
                newNode=Node(data)
                if self.head is None:
                        self.head=newNode
                else:                        
                        curr=self.head
                        while curr.next is not None:
                                curr=curr.next
                        curr.next=newNode
        
        def traversal(self):
                if self.head is None:
                        print("List is Empty")
                else:                        
                        curr=self.head
                        while curr is not None:
                                print(curr.data,end=" ")
                                curr=curr.next
                                
        def delete(self,data):
                temp=self.head
                if temp.next is not None:
                        if temp.data==data:
                                self.head=temp.next
                                return 
                        else:
                                prev=None
                                while temp is not None:
                                        if temp.data==data:
                                                prev.next=temp.next
                                                return 
                                        prev=temp
                                        temp=temp.next
                                print("value not Found")
                                
        def insertAtPosition(self,pos,data):
                newNode=Node(data)
                if pos==0:
                        newNode.next=self.head
                        self.head=newNode
                else:
                        curr=self.head
                        prevNode=None
                        count=0
                        while curr is not None and count<pos:
                                prevNode=curr
                                curr=curr.next
                                count+=1
                        prevNode.next=newNode
                        newNode.next=curr
                        
                                
                        
                        
                
                        
s=SingleList()
s.traversal()
s.insert(10)
s.insert(20)
s.insert(30)
s.insert(40)
s.traversal()
print()
s.delete(30)
s.traversal()
print()
s.delete(50)
print()

s.insertAtPosition(2,15)
s.traversal()

