from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
class StockPrice(BaseModel):
    model_config = ConfigDict(extra="forbid")
    symbol: str = Field(min_length=1, max_length=20)
    open: Decimal = Field(gt=0)
    high: Decimal | None = Field(default=None, gt=0)
    low: Decimal | None = Field(default=None, gt=0)
    close: Decimal = Field(gt=0)
    volume: int = Field(ge=0)
    timestamp: datetime
class HistoricalPriceRequest(BaseModel):
    prices: list[StockPrice] = Field(min_length=1)

