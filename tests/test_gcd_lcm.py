
from problem_solving.gcd_lcm import gcd, lcm


def test_gcd_of_12_and_18():
    assert gcd(12, 18) == 6


def test_gcd_of_coprime_numbers():
    assert gcd(7, 13) == 1


def test_gcd_with_zero():
    assert gcd(0, 5) == 5


def test_gcd_of_two_zeros():
    assert gcd(0, 0) == 0


def test_gcd_with_negative_number():
    assert gcd(-12, 18) == 6


def test_lcm_of_12_and_18():
    assert lcm(12, 18) == 36


def test_lcm_of_coprime_numbers():
    assert lcm(7, 13) == 91


def test_lcm_with_zero():
    assert lcm(0, 5) == 0


def test_lcm_of_two_zeros():
    assert lcm(0, 0) == 0


def test_lcm_of_negative_numbers():
    assert lcm(-10, -15) == 30
