from fastapi import APIRouter
from app.schemas.company_research import CompanyResearchRequest
from app.services.company_research import (
    generate_company_research_report
)
router = APIRouter(
    prefix="/api/v1/company-research",
    tags=["Company Research"]
)
@router.post("/")
def generate_research(request: CompanyResearchRequest):
    return generate_company_research_report(request)