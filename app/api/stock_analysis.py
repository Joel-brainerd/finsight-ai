from fastapi import APIRouter
from app.schemas.stock_analysis import StockAnalysisRequest
from app.services.stock_analysis import analyze_stock_risk
router = APIRouter(
    prefix="/api/v1/stock-analysis",
    tags=["Stock Analysis"]
)
@router.post("/risk")
def stock_risk_analysis(request: StockAnalysisRequest):
    return analyze_stock_risk(request.prices)