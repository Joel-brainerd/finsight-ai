from fastapi import APIRouter
from app.schemas.financial_health import FinancialHealthRequest
from app.services.financial_health import (
    analyze_company_financial_health
)
router = APIRouter(
    prefix="/api/v1/financial-health",
    tags=["Financial Health"]
)
@router.post("/")
def analyze_financial_health(
    request: FinancialHealthRequest
):
    return analyze_company_financial_health(
        roe=request.roe,
        current_ratio=request.current_ratio,
        debt_to_equity=request.debt_to_equity,
        revenue_growth=request.revenue_growth,
        profit_growth=request.profit_growth,
        revenue_cagr=request.revenue_cagr,
        annualised_volatility=request.annualised_volatility
    )