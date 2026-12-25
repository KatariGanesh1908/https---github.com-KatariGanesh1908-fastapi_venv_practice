
import pytest

from calculator import add, subtract, multiply

@pytest.mark.parametrize("a, b, expected", [
    (10, 20, 30),
    (5, 5, 10),
    (-5, 5, 0),
    (0, 0, 0),
])
def test_addition(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 5),
    (20, 10, 10),
    (5, 10, -5),
    (0, 0, 0),
])
def test_subtraction(a, b, expected):
    assert subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 50),
    (5, 5, 25),
    (-5, 5, -25),
    (0, 10, 0),
])
def test_multiplication(a, b, expected):
    assert multiply(a, b) == expected