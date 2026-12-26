from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_calculate_risk_success():
    response = client.post(
        "/api/v1/risk/",
        json={
            "returns": [0.02, 0.04, 0.06]
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert abs(float(data["average_return"]) - 0.04) < 1e-9
    assert abs(float(data["variance"]) - 0.0002666667) < 1e-9
    assert abs(float(data["standard_deviation"]) - 0.01632993) < 1e-7
    assert abs(float(data["annualised_volatility"]) - 0.25923) < 1e-4
def test_calculate_risk_empty_returns():
    response = client.post(
        "/api/v1/risk/",
        json={
            "returns": []
        }
    )
    assert response.status_code == 422