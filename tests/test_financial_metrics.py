from decimal import Decimal
import pytest
from app.services.financial_metrics import (
    calculate_roe,
    calculate_roa,
    calculate_current_ratio,
    calculate_debt_to_equity,
    calculate_net_profit_margin
)
def test_calculate_roe():
    result = calculate_roe(
        Decimal("50"),
        Decimal("250")
    )
    assert result == Decimal("20")
def test_calculate_roa():
    result = calculate_roa(
        Decimal("50"),
        Decimal("400")
    )
    assert result == Decimal("12.5")
def test_calculate_current_ratio():
    result = calculate_current_ratio(
        Decimal("150"),
        Decimal("75")
    )
    assert result == Decimal("2")
def test_calculate_debt_to_equity():
    result = calculate_debt_to_equity(
        Decimal("100"),
        Decimal("250")
    )
    assert result == Decimal("0.4")
def test_calculate_net_profit_margin():
    result = calculate_net_profit_margin(
        Decimal("50"),
        Decimal("500")
    )
    assert result == Decimal("10")
def test_calculate_roe_with_zero_equity():
    with pytest.raises(ValueError):
        calculate_roe(
            Decimal("50"),
            Decimal("0")
        )
def test_calculate_roa_with_zero_assets():
    with pytest.raises(ValueError):
        calculate_roa(
            Decimal("50"),
            Decimal("0")
        )
def test_calculate_current_ratio_with_zero_liabilities():
    with pytest.raises(ValueError):
        calculate_current_ratio(
            Decimal("150"),
            Decimal("0")
        )
def test_calculate_debt_to_equity_with_zero_equity():
    with pytest.raises(ValueError):
        calculate_debt_to_equity(
            Decimal("100"),
            Decimal("0")
        )
def test_calculate_net_profit_margin_with_zero_revenue():
    with pytest.raises(ValueError):
        calculate_net_profit_margin(
            Decimal("50"),
            Decimal("0")
        )
