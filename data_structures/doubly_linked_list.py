class Node:
    """Represent a node in a doubly linked list."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Implement a doubly linked list."""

    def __init__(self):
        self.head = None

    def insert(self, data):
        """Insert an element at the end of the list."""
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def display(self):
        """Display all elements in the list."""
        current = self.head

        while current:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")


def main():
    dll = DoublyLinkedList()
    dll.insert(10)
    dll.insert(20)
    dll.insert(30)
    dll.display()


if __name__ == "__main__":
    main()