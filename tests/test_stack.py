import pytest

from package.errors import EmptyStructureError
from package.stack import Stack

"""корректные тесты"""

def test_stack_1():
    s = Stack()
    assert len(s) == 0

def test_stack_2():
    s = Stack()
    s.add(1)
    s.add(2)
    assert len(s) == 2
    assert bool(s)
    assert s.find_next() == 2
    assert s.remove() == 2
    assert s.remove() == 1
    assert not s

"""некорректные тесты"""

def test_stack_3():
    s = Stack()
    with pytest.raises(EmptyStructureError):
        s.remove()

def test_stack_4():
    s = Stack()
    with pytest.raises(EmptyStructureError):
        s.find_next()