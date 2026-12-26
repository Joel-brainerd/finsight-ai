from fastapi import APIRouter
from app.schemas.risk import RiskRequest, RiskResponse
from app.services.risk import (
    calculate_average_return,
    calculate_variance,
    calculate_standard_deviation,
    calculate_annualised_volatility
)
router = APIRouter(
    prefix="/api/v1/risk",
    tags=["Risk Analytics"]
)
@router.post("/", response_model=RiskResponse)
def calculate_risk(request: RiskRequest):
    returns = request.returns
    return RiskResponse(
        average_return=calculate_average_return(returns),
        variance=calculate_variance(returns),
        standard_deviation=calculate_standard_deviation(returns),
        annualised_volatility=calculate_annualised_volatility(returns)
    )