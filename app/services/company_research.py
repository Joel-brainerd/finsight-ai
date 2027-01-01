from app.services.financial_metrics import (
    calculate_roe,
    calculate_roa,
    calculate_current_ratio,
    calculate_debt_to_equity,
    calculate_net_profit_margin
)
from app.services.financial_growth import (
    calculate_revenue_growth,
    calculate_net_profit_growth,
    calculate_operating_profit_margin,
    calculate_cagr
)
from app.services.stock_analysis import analyze_stock_risk
from app.services.financial_health import analyze_company_financial_health
def generate_financial_metrics(data):
    return {
        "roe": calculate_roe(
            data.net_profit,
            data.shareholders_equity
        ),
        "roa": calculate_roa(
            data.net_profit,
            data.total_assets
        ),
        "current_ratio": calculate_current_ratio(
            data.current_assets,
            data.current_liabilities
        ),
        "debt_to_equity": calculate_debt_to_equity(
            data.total_debt,
            data.shareholders_equity
        ),
        "net_profit_margin": calculate_net_profit_margin(
            data.net_profit,
            data.revenue
        )
    }
def generate_financial_growth(data):
    return {
        "revenue_growth": calculate_revenue_growth(
            data.previous_revenue,
            data.current_revenue
        ),
        "net_profit_growth": calculate_net_profit_growth(
            data.previous_profit,
            data.current_profit
        ),
        "operating_profit_margin": calculate_operating_profit_margin(
            data.operating_profit,
            data.revenue
        ),
        "cagr": calculate_cagr(
            data.beginning_value,
            data.ending_value,
            data.years
        )
    }
def generate_risk_analysis(data):
    return analyze_stock_risk(data.prices)
def generate_financial_health(
    financial_metrics,
    financial_growth,
    risk_analysis
):
    return analyze_company_financial_health(
        roe=float(financial_metrics["roe"]),
        current_ratio=float(financial_metrics["current_ratio"]),
        debt_to_equity=float(financial_metrics["debt_to_equity"]),
        revenue_growth=float(financial_growth["revenue_growth"]),
        profit_growth=float(financial_growth["net_profit_growth"]),
        revenue_cagr=float(financial_growth["cagr"]),
        annualised_volatility=float(
            risk_analysis["annualised_volatility"]
        )
    )
def generate_financial_health(
    financial_metrics,
    financial_growth,
    risk_analysis
):
    return analyze_company_financial_health(
        roe=float(financial_metrics["roe"]),
        current_ratio=float(financial_metrics["current_ratio"]),
        debt_to_equity=float(financial_metrics["debt_to_equity"]),
        revenue_growth=float(financial_growth["revenue_growth"]),
        profit_growth=float(financial_growth["net_profit_growth"]),
        revenue_cagr=float(financial_growth["cagr"]),
        annualised_volatility=float(
            risk_analysis["annualised_volatility"]
        )*100
    )
def generate_company_research_report(request):
    financial_metrics = generate_financial_metrics(
        request.financial_metrics
    )

    financial_growth = generate_financial_growth(
        request.financial_growth
    )

    risk_analysis = generate_risk_analysis(
        request.historical_data
    )

    financial_health = generate_financial_health(
        financial_metrics,
        financial_growth,
        risk_analysis
    )

    return {
        "financial_metrics": financial_metrics,
        "financial_growth": financial_growth,
        "risk_analysis": risk_analysis,
        "financial_health": financial_health
    }