class Node:
    """Represent a node in a binary tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def inorder(root):
    """Perform inorder traversal of a binary tree."""
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


def main():
    root = Node(10)

    root.left = Node(20)
    root.right = Node(30)

    root.left.left = Node(40)
    root.left.right = Node(50)

    print("Inorder Traversal:")
    inorder(root)
    print()


if __name__ == "__main__":
    main()