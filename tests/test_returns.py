from decimal import Decimal
import pytest
from app.services.returns import calculate_simple_return
def test_positive_return():
    result = calculate_simple_return(
        Decimal("3500"),
        Decimal("3570")
    )
    assert result == Decimal("0.02")
def test_negative_return():
    result = calculate_simple_return(
        Decimal("3500"),
        Decimal("3325")
    )
    assert result == Decimal("-0.05")
def test_zero_previous_price():
    with pytest.raises(ValueError):
        calculate_simple_return(
            Decimal("0"),
            Decimal("3500")
        )
def test_negative_current_price():
    with pytest.raises(ValueError):
        calculate_simple_return(
            Decimal("3500"),
            Decimal("-100")
        )