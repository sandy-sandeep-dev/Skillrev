class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)

    elif value > root.value:
        root.right = insert(root.right, value)

    return root

def search(root, value):
    if root is None:
        return False

    if root.value == value:
        return True

    if value < root.value:
        return search(root.left, value)

    return search(root.right, value)

def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

root = None
numbers = [50, 30, 70, 20, 40, 60, 80]
for number in numbers:
    root = insert(root, number)

print("Binary Search Tree - Inorder Traversal:")
inorder(root)

print("\n")

search_value = int(input("Enter a number to search: "))
if search(root, search_value):
    print(f"{search_value} found in the BST.")
else:
    print(f"{search_value} not found in the BST.")