from fastapi import FastAPI
from app.api.market_data import router as market_data_router
app = FastAPI(
    title="FinSight AI API",
    description="A fintech analytics backend API",
    version="0.1.0",
)
app.include_router(market_data_router)
@app.get("/")
def root():
    return {"message": "FinSight AI API is running"}