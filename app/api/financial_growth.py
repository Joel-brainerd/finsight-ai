from fastapi import APIRouter
from app.schemas.financial_growth import FinancialGrowthRequest
from app.services.financial_growth import (
    calculate_revenue_growth,
    calculate_net_profit_growth,
    calculate_operating_profit_margin,
    calculate_cagr
)
router = APIRouter(
    prefix="/api/v1/financial-growth",
    tags=["Financial Growth"]
)
@router.post("/")
def calculate_financial_growth(
    request: FinancialGrowthRequest
):
    return {
        "revenue_growth": calculate_revenue_growth(
            request.previous_revenue,
            request.current_revenue
        ),
        "net_profit_growth": calculate_net_profit_growth(
            request.previous_profit,
            request.current_profit
        ),
        "operating_profit_margin": calculate_operating_profit_margin(
            request.operating_profit,
            request.revenue
        ),
        "cagr": calculate_cagr(
            request.beginning_value,
            request.ending_value,
            request.years
        )
    }