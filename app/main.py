from fastapi import FastAPI
from app.api.market_data import router as market_data_router
from app.api.returns import router as returns_router
from app.api.risk import router as risk_router
from app.api.stock_analysis import router as stock_analysis_router
from app.api.financial_metrics import router as financial_metrics_router
from app.api.financial_growth import router as financial_growth_router
from app.api.financial_health import router as financial_health_router
from app.api.company_research import router as company_research_router
from app.api.companies import router as companies_router
from app.models.company import Company
from app.models.stock_price import StockPrice
app = FastAPI(
    title="FinSight AI API",
    description="A fintech analytics backend API",
    version="0.1.0",
)
app.include_router(market_data_router)
app.include_router(returns_router)
app.include_router(risk_router)
app.include_router(stock_analysis_router)
app.include_router(financial_metrics_router)
app.include_router(financial_growth_router)
app.include_router(financial_health_router)
app.include_router(company_research_router)
app.include_router(companies_router)
@app.get("/")
def root():
    return {"message": "FinSight AI API is running"}
