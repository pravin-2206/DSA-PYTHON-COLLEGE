class Node:
        def __init__(self,data):
                self.data=data
                self.next=None
                
class SingleLinkedList:
        def __init__(self):
                self.head=None
                
        def append(self,data):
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
                                
        def insertAtposition(self,data,pos):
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
                        
        def deleteAtPosition(self,data):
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
                                print("Value Not Found")
                                            
                


s=SingleLinkedList()
s.traversal()
s.append(10)
s.append(20)
s.append(30)
s.append(40)
s.traversal()
print()
s.insertAtposition(25,2)
s.traversal()
print()
s.deleteAtPosition(50)
s.traversal()
        