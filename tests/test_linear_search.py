from algorithms.linear_search import linear_search


def test_element_found():
    assert linear_search([10, 20, 30, 40], 30) == 2


def test_first_element():
    assert linear_search([10, 20, 30], 10) == 0


def test_last_element():
    assert linear_search([10, 20, 30], 30) == 2


def test_element_not_found():
    assert linear_search([10, 20, 30], 50) == -1


def test_empty_list():
    assert linear_search([], 10) == -1


def test_single_element_found():
    assert linear_search([10], 10) == 0


def test_single_element_not_found():
    assert linear_search([10], 20) == -1


def test_duplicate_elements_returns_first_index():
    assert linear_search([10, 20, 10, 30], 10) == 0
