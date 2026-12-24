from fastapi import APIRouter
from app.schemas.returns import ReturnRequest, ReturnResponse
from app.services.returns import calculate_simple_return
router = APIRouter(
    prefix="/api/v1/returns",
    tags=["Returns"]
)
@router.post("/", response_model=ReturnResponse)
def calculate_return(request: ReturnRequest):
    result = calculate_simple_return(
        request.previous_price,
        request.current_price
    )
    percentage = result * 100
    return ReturnResponse(
        previous_price=request.previous_price,
        current_price=request.current_price,
        simple_return=result,
        percentage_return=percentage
    )