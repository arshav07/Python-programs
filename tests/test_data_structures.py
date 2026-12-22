import pytest

from data_structures.circular_queue import CircularQueue
from data_structures.linked_list import LinkedList
from data_structures.doubly_linked_list import DoublyLinkedList
from data_structures.binary_tree import Node, inorder
from data_structures.graph import dfs
from data_structures.deque_queue import main


# Circular Queue Tests

def test_queue_initially_empty():
    q = CircularQueue(3)
    assert q.is_empty() is True


def test_enqueue_and_dequeue():
    q = CircularQueue(3)
    q.enqueue(10)
    q.enqueue(20)
    assert q.dequeue() == 10
    assert q.dequeue() == 20


def test_queue_full():
    q = CircularQueue(2)
    q.enqueue(10)
    q.enqueue(20)
    assert q.is_full() is True


def test_enqueue_when_full():
    q = CircularQueue(1)
    q.enqueue(10)
    with pytest.raises(OverflowError):
        q.enqueue(20)


def test_dequeue_when_empty():
    q = CircularQueue(2)
    with pytest.raises(IndexError):
        q.dequeue()


def test_invalid_queue_size():
    with pytest.raises(ValueError):
        CircularQueue(0)


def test_circular_queue_wraparound():
    q = CircularQueue(3)
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.dequeue()
    q.enqueue(40)
    assert q.get_elements() == [20, 30, 40]


# Linked List Tests

def test_linked_list_initially_empty():
    linked_list = LinkedList()
    assert linked_list.head is None


def test_linked_list_insert():
    linked_list = LinkedList()
    linked_list.insert(10)
    linked_list.insert(20)
    assert linked_list.head.data == 10
    assert linked_list.head.next.data == 20


def test_linked_list_display(capsys):
    linked_list = LinkedList()
    linked_list.insert(10)
    linked_list.insert(20)
    linked_list.display()
    assert capsys.readouterr().out == "10 -> 20 -> None\n"


# Doubly Linked List Tests

def test_doubly_linked_list_insert():
    dll = DoublyLinkedList()
    dll.insert(10)
    dll.insert(20)

    assert dll.head.data == 10
    assert dll.head.next.data == 20
    assert dll.head.next.prev.data == 10


def test_doubly_linked_list_display(capsys):
    dll = DoublyLinkedList()
    dll.insert(10)
    dll.insert(20)
    dll.display()
    assert capsys.readouterr().out == "10 <-> 20 <-> None\n"


# Binary Tree Tests

def test_binary_tree_inorder(capsys):
    root = Node(10)
    root.left = Node(20)
    root.right = Node(30)

    inorder(root)

    assert capsys.readouterr().out == "20 10 30 "


def test_empty_binary_tree(capsys):
    inorder(None)
    assert capsys.readouterr().out == ""


# Graph DFS Tests

def test_dfs_visits_all_reachable_nodes():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A"],
        "D": ["B"],
    }

    assert dfs(graph, "A") == {"A", "B", "C", "D"}


def test_dfs_missing_node():
    assert dfs({}, "X") == {"X"}


def test_dfs_with_cycle():
    graph = {"A": ["B"], "B": ["A"]}
    assert dfs(graph, "A") == {"A", "B"}


# Deque Queue Tests

def test_deque_queue_main(capsys):
    main()
    output = capsys.readouterr().out

    assert "Queue: [10, 20, 30]" in output
    assert "Removed: 10" in output
    assert "Updated queue: [20, 30]" in output
