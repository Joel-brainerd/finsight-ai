from fastapi.testclient import TestClient
from app.main import app
from app.core.database import get_db
from app.models.company import Company
def test_get_companies(db_session):
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    company = Company(
        symbol="TCS",
        company_name="Tata Consultancy Services",
        sector="Information Technology"
    )
    db_session.add(company)
    db_session.commit()
    response = client.get("/api/v1/companies/")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["symbol"] == "TCS"
    app.dependency_overrides.clear()
def test_get_company_by_symbol(db_session):
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    company = Company(
        symbol="INFY",
        company_name="Infosys",
        sector="Information Technology"
    )
    db_session.add(company)
    db_session.commit()
    response = client.get("/api/v1/companies/INFY")
    assert response.status_code == 200
    assert response.json()["symbol"] == "INFY"
    assert response.json()["company_name"] == "Infosys"
    app.dependency_overrides.clear()
def test_get_company_not_found(db_session):
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    response = client.get("/api/v1/companies/UNKNOWN")
    assert response.status_code == 404
    assert response.json()["detail"] == "Company not found"
    app.dependency_overrides.clear()