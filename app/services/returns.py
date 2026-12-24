from decimal import Decimal
def calculate_simple_return(
    previous_price: Decimal,
    current_price: Decimal
) -> Decimal:
    if previous_price <= 0:
        raise ValueError("Previous price must be greater than zero")
    if current_price < 0:
        raise ValueError("Current price cannot be negative")
    simple_return = (
        current_price - previous_price
    ) / previous_price
    return simple_return
