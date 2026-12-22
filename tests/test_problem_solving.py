from problem_solving.armstrong_number import is_armstrong
from problem_solving.find_largest import find_largest
from problem_solving.remove_duplicates import remove_duplicates
from problem_solving.second_largest import second_largest


# Armstrong Number Tests

def test_armstrong_number():
    assert is_armstrong(153) is True


def test_another_armstrong_number():
    assert is_armstrong(9474) is True


def test_non_armstrong_number():
    assert is_armstrong(123) is False


def test_zero_is_armstrong():
    assert is_armstrong(0) is True


def test_negative_number_is_not_armstrong():
    assert is_armstrong(-153) is False


# Find Largest Tests

def test_find_largest():
    assert find_largest([10, 45, 20, 80, 35]) == 80


def test_find_largest_with_negative_numbers():
    assert find_largest([-10, -5, -20]) == -5


def test_find_largest_single_element():
    assert find_largest([7]) == 7


def test_find_largest_empty_list():
    assert find_largest([]) is None


# Remove Duplicates Tests

def test_remove_duplicates():
    assert remove_duplicates([10, 20, 20, 30, 40]) == [10, 20, 30, 40]


def test_remove_duplicates_preserves_order():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_remove_duplicates_empty_list():
    assert remove_duplicates([]) == []


def test_remove_duplicates_single_element():
    assert remove_duplicates([5]) == [5]


def test_remove_duplicates_does_not_modify_original():
    numbers = [1, 2, 2, 3]
    original = numbers.copy()
    remove_duplicates(numbers)
    assert numbers == original


# Second Largest Tests

def test_second_largest():
    assert second_largest([10, 20, 40, 30, 50]) == 40


def test_second_largest_with_duplicates():
    assert second_largest([10, 20, 40, 40, 50]) == 40


def test_second_largest_with_negative_numbers():
    assert second_largest([-10, -5, -20]) == -10


def test_second_largest_with_one_unique_element():
    assert second_largest([5, 5, 5]) is None


def test_second_largest_empty_list():
    assert second_largest([]) is None
