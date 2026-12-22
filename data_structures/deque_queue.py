"""Queue demonstration using collections.deque.

Renamed from queue.py to avoid shadowing Python's standard-library queue module.
"""

from collections import deque


def main():
    """Demonstrate basic enqueue and dequeue operations with deque."""
    queue = deque()

    queue.append(10)
    queue.append(20)
    queue.append(30)

    print(f"Queue: {list(queue)}")

    if queue:
        print(f"Removed: {queue.popleft()}")
    else:
        print("Queue is empty")

    print(f"Updated queue: {list(queue)}")


if __name__ == "__main__":
    main()
