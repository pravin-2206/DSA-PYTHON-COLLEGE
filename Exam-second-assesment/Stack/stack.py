class Stack:
        def __init__(self):
                self.item=[]
                
        def is_empty(self):
                return len(self.item)==0
        
        def push(self,item):
                self.item.append(item)
                
        def pop(self):
                if len(self.item)==0:
                        return "can not pop stack is empty"
                x=self.item.pop()
                return x
        
        def top(self):
                if len(self.item)==0:
                        return "can not top stack is empty"
                return self.item[-1]
        
        def size(self):
                return len(self.item)
                

s=Stack()
s.push(10)
s.push(20)
s.push(30)
print(f"Stack Values={s.item}")
print(f"popped item={s.pop()}")
print(f"Stack Values={s.item}")