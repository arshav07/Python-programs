from algorithms.binary_search import binary_search


def test_element_found():
    assert binary_search([10, 20, 30, 40, 50], 30) == 2


def test_first_element():
    assert binary_search([10, 20, 30], 10) == 0


def test_last_element():
    assert binary_search([10, 20, 30], 30) == 2


def test_element_not_found():
    assert binary_search([10, 20, 30], 25) == -1


def test_empty_list():
    assert binary_search([], 10) == -1


def test_single_element_found():
    assert binary_search([10], 10) == 0


def test_single_element_not_found():
    assert binary_search([10], 20) == -1
