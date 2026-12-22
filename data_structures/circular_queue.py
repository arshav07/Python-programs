class CircularQueue:
    """Fixed-capacity circular queue implemented with a Python list."""

    def __init__(self, size):
        if size <= 0:
            raise ValueError("Queue size must be a positive integer")

        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        """Return True if the queue has no elements."""
        return self.front == -1

    def is_full(self):
        """Return True if the queue is at full capacity."""
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, value):
        """Add an element to the rear of the queue."""
        if self.is_full():
            raise OverflowError("Queue is full")

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value

    def dequeue(self):
        """Remove and return the element at the front of the queue."""
        if self.is_empty():
            raise IndexError("Queue is empty")

        value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        return value

    def get_elements(self):
        """Return queue elements in logical FIFO order from front to rear."""
        if self.is_empty():
            return []

        elements = []
        index = self.front
        while True:
            elements.append(self.queue[index])
            if index == self.rear:
                break
            index = (index + 1) % self.size

        return elements

    def display(self):
        """Print queue elements in FIFO order."""
        print(f"Queue: {self.get_elements()}")


if __name__ == "__main__":
    q = CircularQueue(5)

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.display()

    print(f"Removed: {q.dequeue()}")
    q.display()
