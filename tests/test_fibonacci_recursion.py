import pytest

from algorithms.fibonacci_dp import fibonacci as fibonacci_dp
from advanced.recursion import factorial as recursive_factorial
from problem_solving.fibonacci import fibonacci as fibonacci_sequence


# Fibonacci Dynamic Programming Tests

def test_fibonacci_dp_zero():
    assert fibonacci_dp(0) == 0


def test_fibonacci_dp_one():
    assert fibonacci_dp(1) == 1


def test_fibonacci_dp_small_number():
    assert fibonacci_dp(6) == 8


def test_fibonacci_dp_large_number():
    assert fibonacci_dp(10) == 55


def test_fibonacci_dp_negative_number():
    with pytest.raises(ValueError):
        fibonacci_dp(-5)


# Recursive Factorial Tests

def test_recursive_factorial_zero():
    assert recursive_factorial(0) == 1


def test_recursive_factorial_one():
    assert recursive_factorial(1) == 1


def test_recursive_factorial_normal_number():
    assert recursive_factorial(5) == 120


def test_recursive_factorial_negative_number():
    with pytest.raises(ValueError):
        recursive_factorial(-3)


# Fibonacci Sequence Tests

def test_fibonacci_sequence_zero():
    assert fibonacci_sequence(0) == []


def test_fibonacci_sequence_one():
    assert fibonacci_sequence(1) == [0]


def test_fibonacci_sequence_multiple_terms():
    assert fibonacci_sequence(7) == [0, 1, 1, 2, 3, 5, 8]


def test_fibonacci_sequence_negative_number():
    with pytest.raises(ValueError):
        fibonacci_sequence(-2)
