import json
from datetime import date
import uuid


from pathlib import Path


def save_data(amount: int, date: date) -> bool:
    existing_data: dict = get_data()

    existing_data[str(uuid.uuid4())] = {
        "Amount": amount,
        "Date": date
    }

    with open(Path(__file__).parent.parent / "service" / "data" / "data.json", "w") as f:
        json.dump(existing_data, f, default=str, indent=4)

    return True


def get_data() -> dict:
    with open(Path(__file__).parent.parent / "service" / "data" / "data.json") as f:
        existing_data: dict = json.load(f)
    
    return existing_data
