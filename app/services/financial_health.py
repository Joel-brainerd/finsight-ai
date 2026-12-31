def score_roe(roe: float) -> int:
    if roe < 0:
        return 0
    elif roe < 5:
        return 20
    elif roe < 10:
        return 40
    elif roe < 15:
        return 60
    elif roe <= 20:
        return 80
    else:
        return 100
def score_liquidity(current_ratio: float) -> int:
    if current_ratio < 0.5:
        return 0
    elif current_ratio < 1.0:
        return 20
    elif current_ratio < 1.5:
        return 40
    elif current_ratio < 2.0:
        return 60
    elif current_ratio <= 3.0:
        return 80
    else:
        return 100
def score_debt(debt_to_equity: float) -> int:
    if debt_to_equity > 2.0:
        return 0
    elif debt_to_equity > 1.5:
        return 20
    elif debt_to_equity > 1.0:
        return 40
    elif debt_to_equity > 0.5:
        return 60
    elif debt_to_equity >= 0.2:
        return 80
    else:
        return 100
def score_growth_rate(growth_rate: float) -> int:
    if growth_rate < 0:
        return 0
    elif growth_rate < 5:
        return 20
    elif growth_rate < 10:
        return 40
    elif growth_rate < 15:
        return 60
    elif growth_rate <= 20:
        return 80
    else:
        return 100
def calculate_growth_score(
    revenue_growth: float,
    profit_growth: float,
    revenue_cagr: float
) -> float:
    revenue_score = score_growth_rate(revenue_growth)
    profit_score = score_growth_rate(profit_growth)
    cagr_score = score_growth_rate(revenue_cagr)
    return (
        revenue_score + profit_score + cagr_score
    ) / 3
def score_risk(annualised_volatility: float) -> int:
    if annualised_volatility > 60:
        return 0
    elif annualised_volatility > 45:
        return 20
    elif annualised_volatility > 30:
        return 40
    elif annualised_volatility > 20:
        return 60
    elif annualised_volatility >= 10:
        return 80
    else:
        return 100
def calculate_financial_health_score(
    profitability_score: float,
    liquidity_score: float,
    debt_score: float,
    growth_score: float,
    risk_score: float
) -> float:
    final_score = (
        profitability_score * 0.25
        + liquidity_score * 0.20
        + debt_score * 0.20
        + growth_score * 0.20
        + risk_score * 0.15
    )
    return round(final_score, 2)
def classify_financial_health(score: float) -> str:
    if score >= 80:
        return "Strong"
    elif score >= 60:
        return "Good"
    elif score >= 40:
        return "Moderate"
    elif score >= 20:
        return "Weak"
    else:
        return "Poor"
def analyze_company_financial_health(
    roe: float,
    current_ratio: float,
    debt_to_equity: float,
    revenue_growth: float,
    profit_growth: float,
    revenue_cagr: float,
    annualised_volatility: float
) -> dict:
    profitability_score = score_roe(roe)
    liquidity_score = score_liquidity(current_ratio)
    debt_score = score_debt(debt_to_equity)
    growth_score = calculate_growth_score(
        revenue_growth,
        profit_growth,
        revenue_cagr
    )
    risk_score = score_risk(annualised_volatility)
    final_score = calculate_financial_health_score(
        profitability_score,
        liquidity_score,
        debt_score,
        growth_score,
        risk_score
    )
    classification = classify_financial_health(final_score)
    return {
        "profitability_score": profitability_score,
        "liquidity_score": liquidity_score,
        "debt_score": debt_score,
        "growth_score": round(growth_score, 2),
        "risk_score": risk_score,
        "financial_health_score": final_score,
        "classification": classification
    }
