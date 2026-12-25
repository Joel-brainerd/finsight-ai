from decimal import Decimal
from app.services.returns import calculate_simple_return
def calculate_historical_returns(prices: list[dict]) -> list[dict]:
    sorted_prices = sorted(
        prices,
        key=lambda record: record["timestamp"]
    )
    processed_records = []
    for index, record in enumerate(sorted_prices):
        if index == 0:
            daily_return = None
        else:
            previous_price = sorted_prices[index - 1]["close"]
            current_price = record["close"]
            daily_return = calculate_simple_return(
                previous_price,
                current_price
            )
        processed_records.append({
            "timestamp": record["timestamp"],
            "close": record["close"],
            "daily_return": daily_return
        })
    return processed_records