import pytest
from are_anagrams import are_anagrams

@pytest.mark.parametrize("a, b, expected", [
    ("listen", "silent", True),
    ("Listen", "silent", True),
    ("клоун", "колун", True),
    ("word", "word", False),
    ("Word", "word", False),
    ("abc", "ab", False),
    ("aab", "abb", False),
    ("", "", False),
])
def test_are_anagrams(a, b, expected):
    assert are_anagrams(a, b) == expected