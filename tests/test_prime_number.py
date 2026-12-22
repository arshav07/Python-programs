
from problem_solving.prime_number import is_prime


def test_two_is_prime():
    assert is_prime(2) is True


def test_seven_is_prime():
    assert is_prime(7) is True


def test_nine_is_not_prime():
    assert is_prime(9) is False


def test_one_is_not_prime():
    assert is_prime(1) is False


def test_zero_is_not_prime():
    assert is_prime(0) is False


def test_negative_number_is_not_prime():
    assert is_prime(-5) is False


def test_large_prime_number():
    assert is_prime(97) is True
