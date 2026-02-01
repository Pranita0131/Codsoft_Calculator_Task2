import math
import pytest
from calculator import add, subtract, multiply, divide, floor_divide, modulus, power, calculate, square_root, log10


def test_basic_ops():
    assert add(3, 7) == 10
    assert subtract(10, 7) == 3
    assert multiply(3, 7) == 21
    assert power(2, 3) == 8


def test_division():
    assert divide(8, 4) == 2
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_floor_and_mod():
    assert floor_divide(7, 3) == 2
    assert modulus(7, 3) == 1
    with pytest.raises(ZeroDivisionError):
        floor_divide(1, 0)
    with pytest.raises(ZeroDivisionError):
        modulus(1, 0)


def test_unary_ops():
    assert square_root(16) == 4
    assert log10(100) == 2
    with pytest.raises(ValueError):
        square_root(-1)
    with pytest.raises(ValueError):
        log10(0)


def test_calculate_dispatch():
    assert calculate("Add (+)", 1, 2) == 3
    assert calculate("Square Root (√)", 25, 0) == 5
    with pytest.raises(ValueError):
        calculate("Nope", 1, 1)
