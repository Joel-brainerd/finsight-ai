from sqlalchemy import Column, Integer, ForeignKey, Numeric, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
class StockPrice(Base):
    __tablename__ = "stock_prices"
    price_id = Column(Integer, primary_key=True, index=True)
    company_id = Column(
        Integer,
        ForeignKey("companies.company_id"),
        nullable=False
    )
    close_price = Column(Numeric(12, 2), nullable=False)
    timestamp = Column(DateTime, nullable=False)
    company = relationship(
        "Company",
        back_populates="stock_prices"
    )