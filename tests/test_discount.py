import pytest
from discount_calculator import calculate_discount

def test_valid_discount():
    # Arrange & Act
    result = calculate_discount(100, 20)

    # Assert
    assert result == 80.0


def test_zero_discount():
    assert calculate_discount(50, 0) == 50.0


def test_invalid_discount_raises_error():
    with pytest.raises(ValueError):
        calculate_discount(100, 150)