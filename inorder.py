class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class Tree:
    def createnode(self,data):
        return Node(data)
    def insert(self,root,data):
        if root is None:
            return self.createnode(data)
        if data < root.data:
            root.left = self.insert(root.left,data)
        else:
            root.right = self.insert(root.right,data)
        return root
    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)
tree = Tree()
root = tree.createnode(5)
print(root.data)
tree.insert(root, 2)
print(root.left.data)
tree.insert(root, 10)
print(root.right.data)
tree.insert(root, 7)
print(root.right.left.data) 
print("inorder traversal is:")     
tree.inorder(root)
        
               
