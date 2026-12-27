from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_stock_analysis_api():
    payload = {
        "prices": [
            {
                "symbol": "TCS",
                "open": 3420,
                "high": 3460,
                "low": 3410,
                "close": 3420,
                "volume": 120000,
                "timestamp": "2026-12-20T00:00:00"
            },
            {
                "symbol": "TCS",
                "open": 3400,
                "high": 3450,
                "low": 3380,
                "close": 3400,
                "volume": 100000,
                "timestamp": "2026-12-18T00:00:00"
            }
        ]
    }
    response = client.post(
        "/api/v1/stock-analysis/risk",
        json=payload
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["historical_data"]) == 2
    assert data["historical_data"][0]["daily_return"] is None
    assert data["average_return"] > 0
    assert data["variance"] == 0
