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
    else:
        root.right = insert(root.right, value)
    return root


def sum_tree_values(root):
    if root is None:
        return 0
    return root.value + sum_tree_values(root.left) + sum_tree_values(root.right)


#Test
values = [20, 10, 30, 5, 15, 25, 35]
root = None
for value in values:
    root = insert(root, value)
print("Сума всіх значень у дереві:", sum_tree_values(root))