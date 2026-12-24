from fastapi import APIRouter
from app.schemas.market_data import StockPrice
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