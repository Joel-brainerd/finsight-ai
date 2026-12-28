from decimal import Decimal
from pydantic import BaseModel, Field
class FinancialMetricsRequest(BaseModel):
    revenue: Decimal = Field(gt=0)
    net_profit: Decimal = Field(ge=0)
    total_assets: Decimal = Field(gt=0)
    shareholders_equity: Decimal = Field(gt=0)
    total_debt: Decimal = Field(ge=0)
    current_assets: Decimal = Field(ge=0)
    current_liabilities: Decimal = Field(gt=0)
