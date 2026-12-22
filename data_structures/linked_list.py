class Node:
    """Represent a node in a singly linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Implement a singly linked list."""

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

    def display(self):
        """Display all elements in the linked list."""
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


def main():
    linked_list = LinkedList()
    linked_list.insert(10)
    linked_list.insert(20)
    linked_list.insert(30)
    linked_list.display()


if __name__ == "__main__":
    main()