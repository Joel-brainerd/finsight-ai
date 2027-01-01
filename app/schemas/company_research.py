from pydantic import BaseModel
from app.schemas.financial_metrics import FinancialMetricsRequest
from app.schemas.financial_growth import FinancialGrowthRequest
from app.schemas.market_data import HistoricalPriceRequest
class CompanyResearchRequest(BaseModel):
    financial_metrics: FinancialMetricsRequest
    financial_growth: FinancialGrowthRequest
    historical_data: HistoricalPriceRequest