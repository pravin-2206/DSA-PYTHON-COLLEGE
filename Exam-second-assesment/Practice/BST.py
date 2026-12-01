class Node:
        def __init__(self,data):
                self.left=None
                self.data=data
                self.right=None
                
class BST:
        def __init__(self):
                self.root=None
                
        def Insert(self,newNode):
                if self.root is None:
                        self.root=newNode
                else:
                        temp=self.root
                        while True:
                                if newNode.data<self.root.data:
                                        if temp.left is None:
                                                temp.left=newNode
                                                return
                                        else:
                                                temp=temp.left
                                else:
                                        if temp.right is None:
                                                temp.right=newNode
                                                return
                                        else:
                                                temp=temp.right
                                                
        def inorder(self,rt):
                if rt is None:
                        return
                self.inorder(rt.left)
                print(rt.data,end=" ")
                self.inorder(rt.right)
                
        def preorder(self,rt):
                if rt is None:
                        return
                print(rt.data,end=" ")
                self.preorder(rt.left)
                self.preorder(rt.right)
                
        def postorder(self,rt):
                if rt is None:
                        return
                self.postorder(rt.left)
                self.postorder(rt.right)
                print(rt.data,end=" ")
                
        def Find_min(self,rt):
                if rt is None:
                        return None
                curr=rt
                while curr.left is not None:
                        curr=curr.left
                return curr.data
        
        def Find_Max(self,rt):
                if rt is None:
                        return None
                
                curr=rt
                while curr.right is not None:
                        curr=curr.right
                return curr.data
                
bst=BST()
bst.Insert(Node(10))
bst.Insert(Node(9))
bst.Insert(Node(13))
bst.Insert(Node(43))
bst.Insert(Node(40))

print("Inorder BST:")
bst.inorder(bst.root)

print("\nPreorder BST:")
bst.preorder(bst.root)

print("\nPostorder BST:")
bst.postorder(bst.root)


print("\nSmallest Number:")
print(bst.Find_min(bst.root))

print("\nLargest Number :")
print(bst.Find_Max(bst.root))
                