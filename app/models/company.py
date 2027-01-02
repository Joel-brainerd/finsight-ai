from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base
class Company(Base):
    __tablename__ = "companies"
    company_id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String(20), unique=True, nullable=False, index=True)
    company_name = Column(String(150), nullable=False)
    sector = Column(String(100), nullable=True)
    stock_prices = relationship(
        "StockPrice",
        back_populates="company"
    )