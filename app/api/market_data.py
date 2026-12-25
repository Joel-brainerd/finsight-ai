from fastapi import APIRouter
from app.schemas.market_data import StockPrice
from app.schemas.market_data import HistoricalPriceRequest
from app.services.historical_data import calculate_historical_returns
router = APIRouter(
    prefix="/api/v1/market-data",
    tags=["Market Data"]
)
@router.post("/")
def create_market_data(stock: StockPrice):
    return {
        "message": "Market data received successfully",
        "data": stock
    }
@router.post("/historical")
def process_historical_data(request: HistoricalPriceRequest):
    result = calculate_historical_returns(request.prices)
    return {
        "message": "Historical data processed successfully",
        "data": result
    }