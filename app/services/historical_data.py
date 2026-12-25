from app.services.returns import calculate_simple_return
def get_field(record, field):
    if isinstance(record, dict):
        return record[field]
    return getattr(record, field)
def calculate_historical_returns(prices: list) -> list:
    sorted_prices = sorted(
        prices,
        key=lambda record: get_field(record, "timestamp")
    )
    processed_records = []
    for index, record in enumerate(sorted_prices):
        timestamp = get_field(record, "timestamp")
        close = get_field(record, "close")
        if index == 0:
            daily_return = None
        else:
            previous_price = get_field(
                sorted_prices[index - 1],
                "close"
            )
            daily_return = calculate_simple_return(
                previous_price,
                close
            )
        processed_records.append({
            "timestamp": timestamp,
            "close": close,
            "daily_return": daily_return
        })
    return processed_records