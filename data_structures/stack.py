class Stack:
    """Implement a stack using a Python list."""

    def __init__(self):
        self.items = []

    def push(self, value):
        """Add an element to the top of the stack."""
        self.items.append(value)

    def pop(self):
        """Remove and return the top element."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        """Return the top element without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        """Check whether the stack is empty."""
        return len(self.items) == 0

    def size(self):
        """Return the number of elements in the stack."""
        return len(self.items)


def main():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("Stack:", stack.items)
    print("Top element:", stack.peek())
    print("Removed:", stack.pop())
    print("Updated stack:", stack.items)


if __name__ == "__main__":
    main()