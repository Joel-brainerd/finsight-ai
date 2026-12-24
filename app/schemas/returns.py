from decimal import Decimal
from pydantic import BaseModel, Field
class ReturnRequest(BaseModel):
    previous_price: Decimal = Field(gt=0)
    current_price: Decimal = Field(ge=0)
class ReturnResponse(BaseModel):
    previous_price: Decimal
    current_price: Decimal
    simple_return: Decimal
    percentage_return: Decimal