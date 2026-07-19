from datetime import date

from app.model.model import SummaryRequest
from app.utils.data import get_data

def main(request: SummaryRequest) -> float:
    balance = 0.0

    transactions: dict = get_data()

    for transaction in transactions.values():
        transaction_date = date.fromisoformat(transaction["Date"])

        if transaction_date <= request.date:
            balance += transaction["Amount"]

    return balance
