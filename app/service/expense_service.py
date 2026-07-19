from app.model.model import ExpenseRequest, BaseResponse
from app.utils.data import save_data

def main(request: ExpenseRequest) -> BaseResponse:
    return BaseResponse(success=save_data(request.amount, request.date))
