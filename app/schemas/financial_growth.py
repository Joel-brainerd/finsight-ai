from decimal import Decimal
from pydantic import BaseModel, Field
class FinancialGrowthRequest(BaseModel):
    previous_revenue: Decimal = Field(gt=0)
    current_revenue: Decimal = Field(ge=0)
    previous_profit: Decimal = Field(gt=0)
    current_profit: Decimal
    operating_profit: Decimal
    revenue: Decimal = Field(gt=0)
    beginning_value: Decimal = Field(gt=0)
    ending_value: Decimal = Field(gt=0)
    years: int = Field(gt=0)