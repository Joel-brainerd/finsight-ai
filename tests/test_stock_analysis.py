from datetime import datetime
from decimal import Decimal
import pytest
from app.services.stock_analysis import analyze_stock_risk
def test_analyze_stock_risk():
    prices = [
        {
            "timestamp": datetime(2026, 12, 20),
            "close": Decimal("3420")
        },
        {
            "timestamp": datetime(2026, 12, 18),
            "close": Decimal("3400")
        },
        {
            "timestamp": datetime(2026, 12, 24),
            "close": Decimal("3570")
        }
    ]
    result = analyze_stock_risk(prices)
    assert len(result["historical_data"]) == 3
    assert result["historical_data"][0]["daily_return"] is None
    assert result["average_return"] > 0
    assert result["variance"] > 0
    assert result["standard_deviation"] > 0
    assert result["annualised_volatility"] > 0
def test_analyze_stock_risk_with_insufficient_prices():
    prices = [
        {
            "timestamp": datetime(2026, 12, 18),
            "close": Decimal("3400")
        }
    ]
    with pytest.raises(ValueError):
        analyze_stock_risk(prices)
