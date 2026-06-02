class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class Tree:
    def createnode(self,data):
        return Node(data)
    def insert(self,node,data):
        if node is None:
            return self.createnode(data)
        if data < node.data:
            node.left = self.insert(node.left, data)
        else:
            node.right = self.insert(node.right, data)
        return node	
tree = Tree()
root = tree.createnode(5)
print(root.data)
tree.insert(root, 2)
print(root.left.data)
tree.insert(root, 10)
print(root.right.data)
tree.insert(root, 7)
print(root.right.left.data)