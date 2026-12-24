from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_positive_return_api():
    response = client.post(
        "/api/v1/returns/",
        json={
            "previous_price": "3500",
            "current_price": "3570"
        }
    )
    assert response.status_code == 200
    assert response.json()["simple_return"] == "0.02"
    assert response.json()["percentage_return"] == "2.00"
def test_negative_return_api():
    response = client.post(
        "/api/v1/returns/",
        json={
            "previous_price": "3500",
            "current_price": "3325"
        }
    )
    assert response.status_code == 200
    assert response.json()["simple_return"] == "-0.05"
    assert response.json()["percentage_return"] == "-5.00"
def test_zero_previous_price_rejected():
    response = client.post(
        "/api/v1/returns/",
        json={
            "previous_price": "0",
            "current_price": "3500"
        }
    )
    assert response.status_code == 422
def test_negative_current_price_rejected():
    response = client.post(
        "/api/v1/returns/",
        json={
            "previous_price": "3500",
            "current_price": "-100"
        }
    )
    assert response.status_code == 422