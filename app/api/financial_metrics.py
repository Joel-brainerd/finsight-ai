from fastapi import APIRouter
from app.schemas.financial_metrics import FinancialMetricsRequest
from app.services.financial_metrics import (
    calculate_roe,
    calculate_roa,
    calculate_current_ratio,
    calculate_debt_to_equity,
    calculate_net_profit_margin
)
router = APIRouter(
    prefix="/api/v1/financial-metrics",
    tags=["Financial Metrics"]
)
@router.post("/")
def calculate_financial_metrics(request: FinancialMetricsRequest):
    return {
        "roe": calculate_roe(
            request.net_profit,
            request.shareholders_equity
        ),
        "roa": calculate_roa(
            request.net_profit,
            request.total_assets
        ),
        "current_ratio": calculate_current_ratio(
            request.current_assets,
            request.current_liabilities
        ),
        "debt_to_equity": calculate_debt_to_equity(
            request.total_debt,
            request.shareholders_equity
        ),
        "net_profit_margin": calculate_net_profit_margin(
            request.net_profit,
            request.revenue
        )
    }
