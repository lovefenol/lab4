import pytest
from combine_dicts import combine_dicts

@pytest.mark.parametrize("d1, d2, expected", [
    ({"a": 1, "b": 2}, {"c": 3}, {"a": 1, "b": 2, "c": 3}),
    ({"a": 1, "b": 2}, {"b": 20, "c": 3}, {"a": 1, "b": 20, "c": 3}),
    ({}, {"a": 1}, {"a": 1}),
    ({"a": 1}, {}, {"a": 1}),
    ({}, {}, {}),
])
def test_combine_dicts(d1, d2, expected):
    result = combine_dicts(d1, d2)
    assert result == expected
    assert list(result.keys()) == list(expected.keys())

def test_combine_dicts_no_mutation():
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 99, "c": 3}

    result = combine_dicts(d1, d2)

    assert d1 == {"a": 1, "b": 2}
    assert d2 == {"b": 99, "c": 3}
    assert result == {"a": 1, "b": 99, "c": 3}