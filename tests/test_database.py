from app.models.company import Company
from decimal import Decimal
from datetime import datetime
from app.models.stock_price import StockPrice
def test_create_company(db_session):
    company = Company(
        symbol="TCS",
        company_name="Tata Consultancy Services",
        sector="Information Technology"
    )
    db_session.add(company)
    db_session.commit()
    saved_company = db_session.query(Company).filter(
        Company.symbol == "TCS"
    ).first()
    assert saved_company is not None
    assert saved_company.symbol == "TCS"
    assert saved_company.company_name == "Tata Consultancy Services"
def test_create_company(db_session):
    company = Company(
        symbol="TCS",
        company_name="Tata Consultancy Services",
        sector="Information Technology"
    )
    db_session.add(company)
    db_session.commit()
    saved_company = db_session.query(Company).filter(
        Company.symbol == "TCS"
    ).first()
    assert saved_company is not None
    assert saved_company.symbol == "TCS"
    assert saved_company.company_name == "Tata Consultancy Services"
def test_company_stock_price_relationship(db_session):
    company = Company(
        symbol="INFY",
        company_name="Infosys",
        sector="Information Technology"
    )
    stock_price = StockPrice(
        close_price=Decimal("1500.00"),
        timestamp=datetime.now()
    )
    company.stock_prices.append(stock_price)
    db_session.add(company)
    db_session.commit()
    saved_company = db_session.query(Company).filter(
        Company.symbol == "INFY"
    ).first()
    assert saved_company is not None
    assert len(saved_company.stock_prices) == 1
    assert saved_company.stock_prices[0].close_price == Decimal("1500.00")
def test_retrieve_company(db_session):
    company = Company(
        symbol="WIPRO",
        company_name="Wipro Limited",
        sector="Information Technology"
    )
    db_session.add(company)
    db_session.commit()
    result = db_session.query(Company).filter(
        Company.symbol == "WIPRO"
    ).first()
    assert result is not None
    assert result.company_name == "Wipro Limited"
def test_duplicate_company_symbol_rejected(db_session):
    from sqlalchemy.exc import IntegrityError
    company1 = Company(
        symbol="TCS",
        company_name="Tata Consultancy Services",
        sector="Information Technology"
    )
    company2 = Company(
        symbol="TCS",
        company_name="TCS Duplicate",
        sector="Information Technology"
    )
    db_session.add(company1)
    db_session.commit()
    db_session.add(company2)
    try:
        db_session.commit()
        assert False, "Duplicate symbol should not be allowed"
    except IntegrityError:
        db_session.rollback()
from sqlalchemy.exc import IntegrityError
def test_stock_price_requires_existing_company(db_session):
    stock_price = StockPrice(
        company_id=9999,
        close_price=Decimal("1500.00"),
        timestamp=datetime.now()
    )
    db_session.add(stock_price)
    try:
        db_session.commit()
        assert False, "Foreign key constraint should reject this record"
    except IntegrityError:
        db_session.rollback()