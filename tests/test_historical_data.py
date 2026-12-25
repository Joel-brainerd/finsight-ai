from datetime import datetime
from decimal import Decimal
from app.services.historical_data import calculate_historical_returns
def test_historical_prices_are_sorted():
    prices = [
        {
            "timestamp": datetime(2026, 12, 20),
            "close": Decimal("3420")
        },
        {
            "timestamp": datetime(2026, 12, 18),
            "close": Decimal("3400")
        }
    ]
    result = calculate_historical_returns(prices)
    assert result[0]["timestamp"] < result[1]["timestamp"]
def test_first_return_is_none():
    prices = [
        {
            "timestamp": datetime(2026, 12, 18),
            "close": Decimal("3400")
        }
    ]
    result = calculate_historical_returns(prices)
    assert result[0]["daily_return"] is None
def test_historical_returns_calculation():
    prices = [
        {
            "timestamp": datetime(2026, 12, 18),
            "close": Decimal("3400")
        },
        {
            "timestamp": datetime(2026, 12, 20),
            "close": Decimal("3420")
        }
    ]
    result = calculate_historical_returns(prices)
    assert result[1]["daily_return"] == (
        Decimal("20") / Decimal("3400")
    )