from app.services.historical_data import calculate_historical_returns
from app.services.risk import (
    calculate_average_return,
    calculate_variance,
    calculate_standard_deviation,
    calculate_annualised_volatility
)
def analyze_stock_risk(prices: list) -> dict:
    historical_records = calculate_historical_returns(prices)
    returns = [
        record["daily_return"]
        for record in historical_records
        if record["daily_return"] is not None
    ]
    if not returns:
        raise ValueError("At least two prices are required")
    return {
        "historical_data": historical_records,
        "average_return": calculate_average_return(returns),
        "variance": calculate_variance(returns),
        "standard_deviation": calculate_standard_deviation(returns),
        "annualised_volatility": calculate_annualised_volatility(returns)
    }