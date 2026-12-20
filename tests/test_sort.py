import random

import pytest

from package.errors import InvalidTypeError
from package.sort import bubble_sort, merge_sort

"""корректные тесты"""

@pytest.mark.parametrize("sort_fn", [bubble_sort, merge_sort])
@pytest.mark.parametrize("seed", [0, 2, 53, 732])
def test_sort_1(sort_fn, seed):
    rng = random.Random(seed)
    arr = [rng.randint(-10**6, 10**6) for i in range(200)]
    expected = sorted(arr)
    result = sort_fn(arr.copy())
    assert result == expected

@pytest.mark.parametrize("sort_fn", [bubble_sort, merge_sort])
@pytest.mark.parametrize("arr, expected", [
    ([], []),
    ([5], [5]),
    ([2, 1, 2, 1, 2], [1, 1, 2, 2, 2]),
    ([-1, -5, 3, 0, -5], [-5, -5, -1, 0, 3]),
    ([1, 2, 3], [1, 2, 3]),
    ([3, 2, 1], [1, 2, 3]),
])
def test_sort_2(sort_fn, arr, expected):
    assert sort_fn(arr.copy()) == expected


def test_sort_3():
    arr = [3, 1, 2]
    result = bubble_sort(arr)
    assert result is arr
    assert arr == [1, 2, 3]


def test_sort_4():
    arr = [3, 1, 2]
    original = arr.copy()
    result = merge_sort(arr)
    assert arr == original
    assert result == [1, 2, 3]
    assert result is not arr


def test_sort_5():
    rng = random.Random(42)
    arr = [rng.randint(-10**6, 10**6) for i in range(10_000)]
    result = merge_sort(arr)
    assert result == sorted(arr)

"""некорректные тесты"""

def test_sort_6():
    with pytest.raises(InvalidTypeError):
        bubble_sort("abc")
    with pytest.raises(InvalidTypeError):
        merge_sort(123)