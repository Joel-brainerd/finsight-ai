from pydantic import BaseModel,Field
class FinancialHealthRequest(BaseModel):
    roe: float
    current_ratio: float = Field(ge=0)
    debt_to_equity: float = Field(ge=0)
    revenue_growth: float
    profit_growth: float
    revenue_cagr: float
    annualised_volatility: float = Field(ge=0)
