import pytest

from package.errors import InvalidTypeError, InvalidValueError
from package.generators import gen_duplicate, gen_inv, gen_random, gen_sort, gen_sort_2

ALL_GENERATORS = [gen_random, gen_sort, gen_inv, gen_sort_2, gen_duplicate]

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_1(gen):
    assert gen(100, 42) == gen(100, 42)

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_2(gen):
    assert gen(1000, 42) != gen(1000, 43)

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_3(gen):
    assert gen(0, 42) == []

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_4(gen):
    result = gen(1, 42)
    assert len(result) == 1

def test_gen_5():
    arr = gen_sort(200, 42)
    assert arr == sorted(arr)

def test_gen_6():
    arr = gen_inv(200, 42)
    assert arr == sorted(arr, reverse=True)

def test_gen_7():
    assert gen_inv(200, 42) == gen_sort(200, 42)[::-1]

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_8(gen):
    with pytest.raises(InvalidTypeError):
        gen("10", 42)
    with pytest.raises(InvalidTypeError):
        gen(1.5, 42)

@pytest.mark.parametrize("gen", ALL_GENERATORS)
def test_gen_9(gen):
    with pytest.raises(InvalidValueError):
        gen(-1, 42)