from app.model.model import IncomeRequest, BaseResponse
from app.utils.data import save_data

def main(request: IncomeRequest) -> BaseResponse:
    return BaseResponse(success=save_data(request.amount, request.date))
