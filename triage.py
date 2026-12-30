from typing import Literal
from pydantic import BaseModel
from config import client, model

class Ticket(BaseModel):
    category: Literal["order_status", "return", "complaint", "general"]
    urgency: Literal["low", "medium", "high"]
    order_number: str | None

def classify(message):
    response = client.models.generate_content(
        model = model,
        contents = message,
        config = {
            "response_mime_type": "application/json",
            "response_schema": Ticket
        }
    )
    return response.parsed

if __name__ == "__main__":
    print(classify("Where is my order 1045? I need it today!"))