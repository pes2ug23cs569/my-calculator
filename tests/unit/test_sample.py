import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from calculator import add, subtract
from calculator import add, subtract
from calculator import multiply, divide

def test_addition():
    assert 1 + 2 == 3
def test_add_negative_numbers():
    assert add(-1, -1) == -2
    assert add(-5, 3) == -2

def test_subtract_negative_numbers():
    assert subtract(-1, -1) == 0
    assert subtract(-5, -3) == -2

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, 4) == -4

def test_divide():
    assert divide(6, 3) == 2
    assert divide(-8, 2) == -4

def test_divide_by_zero():
    import pytest
    with pytest.raises(ValueError):
        divide(5, 0)
