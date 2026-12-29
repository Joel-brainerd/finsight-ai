from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_financial_growth_api():
    response = client.post(
        "/api/v1/financial-growth/",
        json={
            "previous_revenue": 1000,
            "current_revenue": 1200,
            "previous_profit": 200,
            "current_profit": 260,
            "operating_profit": 200,
            "revenue": 800,
            "beginning_value": 1000,
            "ending_value": 1440,
            "years": 2
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert float(data["revenue_growth"]) == 20
    assert float(data["net_profit_growth"]) == 30
    assert float(data["operating_profit_margin"]) == 25
    assert float(data["cagr"]) == 20
def test_financial_growth_invalid_revenue():
    response = client.post(
        "/api/v1/financial-growth/",
        json={
            "previous_revenue": 0,
            "current_revenue": 1200,
            "previous_profit": 200,
            "current_profit": 260,
            "operating_profit": 200,
            "revenue": 800,
            "beginning_value": 1000,
            "ending_value": 1440,
            "years": 2
        }
    )
    assert response.status_code == 422