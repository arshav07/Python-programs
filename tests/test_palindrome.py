
from problem_solving.palindrome import is_palindrome


def test_madam_is_palindrome():
    assert is_palindrome("madam") is True


def test_palindrome_ignores_uppercase():
    assert is_palindrome("Madam") is True


def test_level_is_palindrome():
    assert is_palindrome("Level") is True


def test_hello_is_not_palindrome():
    assert is_palindrome("hello") is False


def test_single_character_is_palindrome():
    assert is_palindrome("a") is True


def test_empty_string_is_palindrome():
    assert is_palindrome("") is True


def test_two_different_characters_are_not_palindrome():
    assert is_palindrome("ab") is False
