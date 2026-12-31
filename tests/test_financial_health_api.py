from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_financial_health_api():
    response = client.post(
        "/api/v1/financial-health/",
        json={
            "roe": 18,
            "current_ratio": 2.5,
            "debt_to_equity": 0.4,
            "revenue_growth": 8,
            "profit_growth": 17,
            "revenue_cagr": 22,
            "annualised_volatility": 35
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["financial_health_score"] == 72.67
    assert data["classification"] == "Good"
def test_financial_health_negative_debt():
    response = client.post(
        "/api/v1/financial-health/",
        json={
            "roe": 18,
            "current_ratio": 2.5,
            "debt_to_equity": -0.4,
            "revenue_growth": 8,
            "profit_growth": 17,
            "revenue_cagr": 22,
            "annualised_volatility": 35
        }
    )
    assert response.status_code == 422