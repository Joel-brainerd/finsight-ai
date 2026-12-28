from decimal import Decimal
def calculate_roe(
    net_profit: Decimal,
    shareholders_equity: Decimal
) -> Decimal:
    if shareholders_equity <= 0:
        raise ValueError("Shareholders' equity must be greater than zero")
    return (net_profit / shareholders_equity) * Decimal("100")
def calculate_roa(
    net_profit: Decimal,
    total_assets: Decimal
) -> Decimal:
    if total_assets <= 0:
        raise ValueError("Total assets must be greater than zero")
    return (net_profit / total_assets) * Decimal("100")
def calculate_current_ratio(
    current_assets: Decimal,
    current_liabilities: Decimal
) -> Decimal:
    if current_liabilities <= 0:
        raise ValueError("Current liabilities must be greater than zero")
    return current_assets / current_liabilities
def calculate_debt_to_equity(
    total_debt: Decimal,
    shareholders_equity: Decimal
) -> Decimal:
    if shareholders_equity <= 0:
        raise ValueError("Shareholders' equity must be greater than zero")

    return total_debt / shareholders_equity
def calculate_net_profit_margin(
    net_profit: Decimal,
    revenue: Decimal
) -> Decimal:
    if revenue <= 0:
        raise ValueError("Revenue must be greater than zero")
    return (net_profit / revenue) * Decimal("100")
