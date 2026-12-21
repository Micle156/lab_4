import pytest

from package.errors import InvalidTypeError, InvalidValueError
from package.recur import fast_pow, fast_pow_iter

"""корректные тесты"""

def test_recur_1():
    assert fast_pow(5, 0) == 1
    assert fast_pow(3, 4) == 81
    assert fast_pow(100, 2) == 10000

def test_recur_1_2():
    assert fast_pow_iter(5, 0) == 1
    assert fast_pow_iter(3, 4) == 81
    assert fast_pow_iter(100, 2) == 10000

"""некорректные тесты"""

def test_recur_2():
    with pytest.raises(InvalidValueError):
        fast_pow(10, -32)

def test_recur_3():
    with pytest.raises(InvalidTypeError):
        fast_pow(45, True)

def test_recur_4():
    with pytest.raises(InvalidTypeError):
        fast_pow(45, "4")

def test_reccur_5():
    with pytest.raises(InvalidTypeError):
        fast_pow(45, 1.56)

def test_recur_2_2():
    with pytest.raises(InvalidValueError):
        fast_pow_iter(10, -32)

def test_recur_3_2():
    with pytest.raises(InvalidTypeError):
        fast_pow_iter(45, True)

def test_recur_4_2():
    with pytest.raises(InvalidTypeError):
        fast_pow_iter(45, "4")

def test_reccur_5_2():
    with pytest.raises(InvalidTypeError):
        fast_pow_iter(45, 1.56)