from decimal import Decimal
def calculate_average_return(returns: list[Decimal]) -> Decimal:
    if not returns:
        raise ValueError("Returns list cannot be empty")
    average_return = sum(returns) / Decimal(len(returns))
    return average_return
def calculate_variance(returns: list[Decimal]) -> Decimal:
    if not returns:
        raise ValueError("Returns list cannot be empty")
    average_return = calculate_average_return(returns)
    squared_deviations = [
        (value - average_return) ** 2
        for value in returns
    ]
    variance = sum(squared_deviations) / Decimal(len(returns))
    return variance
def calculate_standard_deviation(
    returns: list[Decimal]
) -> Decimal:
    variance = calculate_variance(returns)
    standard_deviation = variance.sqrt()
    return standard_deviation
def calculate_annualised_volatility(
    returns: list[Decimal]
) -> Decimal:
    daily_volatility = calculate_standard_deviation(returns)
    trading_days = Decimal("252")
    annualised_volatility = (
        daily_volatility * trading_days.sqrt()
    )
    return annualised_volatility
