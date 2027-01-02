from pydantic import BaseModel, ConfigDict
class CompanyResponse(BaseModel):
    company_id: int
    symbol: str
    company_name: str
    sector: str | None = None
    model_config = ConfigDict(from_attributes=True)