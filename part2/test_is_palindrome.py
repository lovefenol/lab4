import pytest
from is_palindrome import is_palindrome

@pytest.mark.parametrize("value, expected", [
    ("radar", True),
    ("Level", True),
    ("Шалаш", True),
    ("hello", False),
    ("", True),
    ("лл", True),
    (12321, True),
    (12345, False),
    (0, True),
])
def test_is_palindrome(value, expected):
    assert is_palindrome(value) == expected