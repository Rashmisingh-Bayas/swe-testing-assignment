import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
from quick_calc.calculator import Calculator

calc = Calculator()


def test_addition():
    assert calc.add(5, 3) == 8


def test_subtraction():
    assert calc.subtract(10, 4) == 6


def test_multiplication():
    assert calc.multiply(6, 7) == 42


def test_division():
    assert calc.divide(10, 2) == 5


def test_division_by_zero():
    with pytest.raises(ValueError):
        calc.divide(10, 0)


def test_negative_numbers():
    assert calc.add(-5, -3) == -8


def test_decimal_numbers():
    assert calc.divide(7.5, 2.5) == 3


def test_large_numbers():
    assert calc.multiply(1000000, 2) == 2000000