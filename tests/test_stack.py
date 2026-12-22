import pytest
from data_structures.stack import Stack


def test_stack_initially_empty():
    stack = Stack()
    assert stack.is_empty() is True


def test_push_element():
    stack = Stack()
    stack.push(10)
    assert stack.size() == 1


def test_push_multiple_elements():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    assert stack.size() == 3


def test_peek_returns_top_element():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    assert stack.peek() == 20


def test_peek_does_not_remove_element():
    stack = Stack()
    stack.push(10)
    stack.peek()
    assert stack.size() == 1


def test_pop_returns_last_element():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    assert stack.pop() == 20


def test_pop_follows_lifo():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10


def test_pop_from_empty_stack():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()


def test_peek_empty_stack():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.peek()


def test_size_after_pop():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.pop()
    assert stack.size() == 1
