from ingest import db

def check_order(order_number: str, phone_last4: str) -> dict:
    """Get the status of an order. Needs the order number and the last 4 digits of the customer's phone."""
    result = (db.table("orders").select("status, expected_delivery")
              .eq("order_number", order_number)
              .eq("phone_last4", phone_last4)
              .execute())
    if result.data:
        return result.data[0]
    return {"error": "No order found with these details."}

def create_ticket(issue: str, order_number: str = "") -> dict:
    """Create a support ticket when a customer has a complaint or a problem you cannot solve."""
    result = db.table("tickets").insert({"issue": issue, "order_number": order_number}).execute()
    return {"ticket_id": result.data[0]["id"]}

if __name__ == "__main__":
    print(check_order("1045", "1234"))
    print(create_ticket("order not arrived", "1045"))