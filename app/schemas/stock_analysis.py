from pydantic import BaseModel, Field
from app.schemas.market_data import StockPrice
class StockAnalysisRequest(BaseModel):
    prices: list[StockPrice] = Field(min_length=2)
