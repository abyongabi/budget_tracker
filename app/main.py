from typing import Annotated

from app.model.model import BaseResponse, IncomeRequest, ExpenseRequest, SummaryRequest
from app.service import income_service, expense_service, summary_service

from fastapi import FastAPI, Query


app = FastAPI()


@app.get("/")
def root() -> dict:
    return {"Message": "App is healthy"}


@app.post("/Income")
def income(request: IncomeRequest) -> BaseResponse:
    return income_service.main(request)


@app.post("/Expense")
def expense(request: ExpenseRequest) -> BaseResponse:
    return expense_service.main(request)


@app.get("/Summary")
def summary(request: Annotated[SummaryRequest, Query()]) -> float:
    return summary_service.main(request)