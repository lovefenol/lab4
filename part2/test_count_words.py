import pytest
from count_words import count_words

@pytest.mark.parametrize("sentence, expected", [
    ("шесть семь", 2),
    ("   шесть", 1),
    ("       ", 0),
    ("", 0),
    ("сегодня   солнечный день и мы  идём чинить   мост", 8),
])
def test_count_words(sentence, expected):
    assert count_words(sentence) == expected