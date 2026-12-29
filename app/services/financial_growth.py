from decimal import Decimal
def calculate_revenue_growth(
    previous_revenue: Decimal,
    current_revenue: Decimal
) -> Decimal:
    if previous_revenue <= 0:
        raise ValueError("Previous revenue must be greater than zero")
    if current_revenue < 0:
        raise ValueError("Current revenue cannot be negative")
    growth = (
        (current_revenue - previous_revenue)
        / previous_revenue
    ) * Decimal("100")
    return growth
def calculate_net_profit_growth(
    previous_profit: Decimal,
    current_profit: Decimal
) -> Decimal:
    if previous_profit <= 0:
        raise ValueError(
            "Previous profit must be greater than zero"
        )
    return (
        (current_profit - previous_profit)
        / previous_profit
    ) * Decimal("100")
def calculate_operating_profit_margin(
    operating_profit: Decimal,
    revenue: Decimal
) -> Decimal:
    if revenue <= 0:
        raise ValueError("Revenue must be greater than zero")
    return (
        operating_profit / revenue
    ) * Decimal("100")
def calculate_cagr(
    beginning_value: Decimal,
    ending_value: Decimal,
    years: int
) -> Decimal:
    if beginning_value <= 0:
        raise ValueError(
            "Beginning value must be greater than zero"
        )
    if ending_value <= 0:
        raise ValueError(
            "Ending value must be greater than zero"
        )
    if years <= 0:
        raise ValueError(
            "Years must be greater than zero"
        )
    ratio = ending_value / beginning_value
    cagr = (
        (ratio.ln() / Decimal(years)).exp()
        - Decimal("1")
    ) * Decimal("100")
    return cagr