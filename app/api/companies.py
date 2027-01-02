from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.company import Company
from app.schemas.company import CompanyResponse
router = APIRouter(
    prefix="/api/v1/companies",
    tags=["Companies"]
)
@router.get("/", response_model=list[CompanyResponse])
def get_companies(db: Session = Depends(get_db)):
    companies = db.query(Company).all()
    return companies
@router.get("/{symbol}", response_model=CompanyResponse)
def get_company(symbol: str, db: Session = Depends(get_db)):
    company = db.query(Company).filter(
        Company.symbol == symbol.upper()
    ).first()
    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )
    return company