import pytest
from find_unique import find_unique

@pytest.mark.parametrize("items, expected", [
    ([1, 2, 2, 3, 4, 5, 5], [1, 3, 4]),
    (["a", "b", "b", "b"], ["a"]),
    ([8, 8], []),
    ([3, 14, 7], [3, 14, 7]),
    ([], []),
])
def test_find_unique(items, expected):
    assert find_unique(items) == expected