from decimal import Decimal
import pytest
from app.services.financial_growth import ( 
    calculate_revenue_growth,
    calculate_net_profit_growth,
    calculate_operating_profit_margin,
    calculate_cagr
)
def test_revenue_growth():
    result = calculate_revenue_growth(
        Decimal("1000"),
        Decimal("1200")
    )
    assert result == Decimal("20")
def test_revenue_decline():
    result = calculate_revenue_growth(
        Decimal("1000"),
        Decimal("800")
    )
    assert result == Decimal("-20")
def test_zero_previous_revenue():
    with pytest.raises(ValueError):
        calculate_revenue_growth(
            Decimal("0"),
            Decimal("1200")
        )
def test_negative_current_revenue():
    with pytest.raises(ValueError):
        calculate_revenue_growth(
            Decimal("1000"),
            Decimal("-100")
        )
def test_net_profit_growth():
    result = calculate_net_profit_growth(
        Decimal("200"),
        Decimal("260")
    )
    assert result == Decimal("30")
def test_net_profit_decline():
    result = calculate_net_profit_growth(
        Decimal("200"),
        Decimal("150")
    )
    assert result == Decimal("-25")
def test_zero_previous_profit():
    with pytest.raises(ValueError):
        calculate_net_profit_growth(
            Decimal("0"),
            Decimal("100")
        )
def test_negative_previous_profit():
    with pytest.raises(ValueError):
        calculate_net_profit_growth(
            Decimal("-100"),
            Decimal("50")
        )
def test_operating_profit_margin():
    result = calculate_operating_profit_margin(
        Decimal("200"),
        Decimal("800")
    )
    assert result == Decimal("25")
def test_negative_operating_profit_margin():
    result = calculate_operating_profit_margin(
        Decimal("-100"),
        Decimal("800")
    )
    assert result == Decimal("-12.5")
def test_zero_revenue_for_opm():
    with pytest.raises(ValueError):
        calculate_operating_profit_margin(
            Decimal("200"),
            Decimal("0")
        )
def test_cagr_two_years():
    result = calculate_cagr(
        Decimal("1000"),
        Decimal("1440"),
        2
    )
    assert abs(result - Decimal("20")) < Decimal("0.000001")
def test_cagr_three_years():
    result = calculate_cagr(
        Decimal("500"),
        Decimal("864"),
        3
    )
    assert abs(result - Decimal("20")) < Decimal("0.000001")
def test_cagr_zero_beginning_value():
    with pytest.raises(ValueError):
        calculate_cagr(
            Decimal("0"),
            Decimal("1440"),
            2
        )
def test_cagr_zero_ending_value():
    with pytest.raises(ValueError):
        calculate_cagr(
            Decimal("1000"),
            Decimal("0"),
            2
        )
def test_cagr_zero_years():
    with pytest.raises(ValueError):
        calculate_cagr(
            Decimal("1000"),
            Decimal("1440"),
            0
        )