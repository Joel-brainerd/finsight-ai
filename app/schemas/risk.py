from decimal import Decimal
from pydantic import BaseModel, Field
class RiskRequest(BaseModel):
    returns: list[Decimal] = Field(min_length=1)
class RiskResponse(BaseModel):
    average_return: Decimal
    variance: Decimal
    standard_deviation: Decimal
    annualised_volatility: Decimal