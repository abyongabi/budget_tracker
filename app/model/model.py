from datetime import date

from pydantic import BaseModel


class BaseResponse(BaseModel):
    success: bool


class IncomeRequest(BaseModel):
    amount: float
    date: date


class ExpenseRequest(BaseModel):
    amount: float
    date: date


class SummaryRequest(BaseModel):
    date: date
    