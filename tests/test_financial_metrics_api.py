from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_financial_metrics_api():
    payload = {
        "revenue": 500,
        "net_profit": 50,
        "total_assets": 400,
        "shareholders_equity": 250,
        "total_debt": 100,
        "current_assets": 150,
        "current_liabilities": 75
    }
    response = client.post(
        "/api/v1/financial-metrics/",
        json=payload
    )
    assert response.status_code == 200
    data = response.json()
    assert float(data["roe"]) == 20
    assert float(data["roa"]) == 12.5
    assert float(data["current_ratio"]) == 2
    assert float(data["debt_to_equity"]) == 0.4
    assert float(data["net_profit_margin"]) == 10
def test_financial_metrics_invalid_revenue():
    payload = {
        "revenue": 0,
        "net_profit": 50,
        "total_assets": 400,
        "shareholders_equity": 250,
        "total_debt": 100,
        "current_assets": 150,
        "current_liabilities": 75
    }
    response = client.post(
        "/api/v1/financial-metrics/",
        json=payload
    )
    assert response.status_code == 422
