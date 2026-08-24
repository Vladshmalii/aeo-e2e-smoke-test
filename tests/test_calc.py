import pytest
from src.calc import calculate_tax

def test_calculate_tax_default():
    assert calculate_tax(100.0) == 20.0

def test_calculate_tax_custom_rate():
    assert calculate_tax(200.0, 0.15) == 30.0

def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-10.0)
