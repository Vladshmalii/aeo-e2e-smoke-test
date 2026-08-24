import pytest
from src.calc import calculate_tax, calculate_gross_total

def test_calculate_tax_default():
    assert calculate_tax(100.0) == 20.0

def test_calculate_tax_custom_rate():
    assert calculate_tax(200.0, 0.15) == 30.0

def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-10.0)

def test_calculate_gross_total_no_discount():
    res = calculate_gross_total(100.0, 0.20, 0.0)
    assert res["taxable_amount"] == 100.0
    assert res["tax"] == 20.0
    assert res["gross_total"] == 120.0

def test_calculate_gross_total_with_discount():
    res = calculate_gross_total(100.0, 0.20, 10.0)
    assert res["taxable_amount"] == 90.0
    assert res["tax"] == 18.0
    assert res["gross_total"] == 108.0

def test_calculate_gross_total_discount_exceeds():
    with pytest.raises(ValueError):
        calculate_gross_total(50.0, 0.20, 60.0)
