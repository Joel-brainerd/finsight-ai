from sqlalchemy.orm import joinedload
from app.core.database import SessionLocal
from app.models.company import Company
from app.models.stock_price import StockPrice
db = SessionLocal()
try:
    company = (
        db.query(Company)
        .options(joinedload(Company.stock_prices))
        .filter(Company.symbol == "TCS")
        .first()
    )
    if company:
        print("Company:", company.company_name)
        print("\nStock prices:")
        for price in company.stock_prices:
            print("Closing price:", price.close_price)
    else:
        print("Company not found!")
finally:
    db.close()
