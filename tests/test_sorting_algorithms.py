import pytest

from algorithms.bubble_sort import bubble_sort
from algorithms.selection_sort import selection_sort
from algorithms.insertion_sort import insertion_sort
from algorithms.merge_sort import merge_sort


SORTING_FUNCTIONS = [
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
]


@pytest.mark.parametrize("sort_function", SORTING_FUNCTIONS)
@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([64, 25, 12, 22, 11], [11, 12, 22, 25, 64]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([4, 2, 4, 1, 2], [1, 2, 2, 4, 4]),
        ([], []),
        ([7], [7]),
    ],
)
def test_sorting_cases(sort_function, numbers, expected):
    assert sort_function(numbers) == expected


@pytest.mark.parametrize("sort_function", SORTING_FUNCTIONS)
def test_original_list_is_not_modified(sort_function):
    numbers = [5, 3, 1, 4, 2]
    original = numbers.copy()

    sort_function(numbers)

    assert numbers == original
