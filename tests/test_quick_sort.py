from algorithms.quick_sort import quick_sort


def test_sort_unsorted_list():
    assert quick_sort([8, 3, 1, 7, 0, 10, 2]) == [0, 1, 2, 3, 7, 8, 10]


def test_sort_already_sorted_list():
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_sort_reverse_order_list():
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_sort_list_with_duplicates():
    assert quick_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]


def test_sort_empty_list():
    assert quick_sort([]) == []


def test_sort_single_element():
    assert quick_sort([5]) == [5]


def test_sort_does_not_modify_original_list():
    numbers = [5, 3, 1]
    quick_sort(numbers)
    assert numbers == [5, 3, 1]
