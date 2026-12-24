from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "FinSight AI API is running"
    }
def test_create_market_data():
    payload = {
        "symbol": "TCS",
        "open": "3500",
        "high": "3560",
        "low": "3480",
        "close": "3540",
        "volume": 1200000,
        "timestamp": "2026-12-24T10:00:00+05:30"
    }
    response = client.post(
        "/api/v1/market-data/",
        json=payload
    )
    assert response.status_code == 200
    assert response.json()["data"]["symbol"] == "TCS"
def test_negative_volume_rejected():
    payload = {
        "symbol": "TCS",
        "open": "3500",
        "high": "3560",
        "low": "3480",
        "close": "3540",
        "volume": -100,
        "timestamp": "2026-12-24T10:00:00+05:30"
    }
    response = client.post(
        "/api/v1/market-data/",
        json=payload
    )
    assert response.status_code == 422