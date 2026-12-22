from problem_solving.factorial import factorial


def test_factorial_of_5_returns_120():
    assert factorial(5) == 120


def test_factorial_of_4_returns_24():
    assert factorial(4) == 24


def test_factorial_of_1_returns_1():
    assert factorial(1) == 1


def test_factorial_of_0_returns_1():
    assert factorial(0) == 1


def test_factorial_of_negative_number_returns_none():
    assert factorial(-3) is None
