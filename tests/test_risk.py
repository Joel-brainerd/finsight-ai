from decimal import Decimal
import pytest
from app.services.risk import (
    calculate_average_return,
    calculate_variance,
    calculate_standard_deviation,
    calculate_annualised_volatility
)
returns = [
    Decimal("0.02"),
    Decimal("0.04"),
    Decimal("0.06")
]
def test_calculate_average_return():
    result = calculate_average_return(returns)
    assert result == Decimal("0.04")
def test_calculate_variance():
    result = calculate_variance(returns)
    expected = Decimal("0.0002666666666666666666666666667")
    assert abs(result - expected) < Decimal("1e-28")
def test_calculate_standard_deviation():
    result = calculate_standard_deviation(returns)
    assert abs(
        result - Decimal("0.016329931618554522")
    ) < Decimal("1e-16")
def test_calculate_annualised_volatility():
    result = calculate_annualised_volatility(returns)
    assert abs(
        result - Decimal("0.259230")
    ) < Decimal("0.00001")
def test_average_return_rejects_empty_list():
    with pytest.raises(ValueError):
        calculate_average_return([])
def test_variance_rejects_empty_list():
    with pytest.raises(ValueError):
        calculate_variance([])