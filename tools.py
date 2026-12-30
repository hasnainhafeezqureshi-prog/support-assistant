from config import db

def check_order(order_number: str, phone_last4: str) -> dict:
    """Get the status of an order. Needs the order number and the last 4 digits of the customer's phone."""
    not_found = {"error": "No order found with these details."}
    result = db.table("orders").select("*").eq("order_number", order_number).execute()
    
    if not result.data:
        return not_found
    order = result.data[0]

    if order["failed_attempts"] >= 3:
        return {"error": "Order locked after too many wrong attempts. Offer a support ticket."}

    correct = order["phone_last4"] == phone_last4
    attempts = 0 if correct else order["failed_attempts"] + 1
    db.table("orders").update({"failed_attempts": attempts}).eq("order_number", order_number).execute()

    if not correct:
        return not_found
    return {"status": order["status"], "expected_delivery": order["expected_delivery"]}

def create_ticket(issue: str, order_number: str = "") -> dict:
    """Create a support ticket when a customer has a complaint or a problem you cannot solve."""
    result = db.table("tickets").insert({"issue": issue, "order_number": order_number}).execute()
    return {"ticket_id": result.data[0]["id"]}

if __name__ == "__main__":
    for phone in ["0000", "1111", "2222", "5678"]:
        print(phone, check_order("1046", phone))