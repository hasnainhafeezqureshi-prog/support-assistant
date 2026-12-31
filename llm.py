from config import client, model
from tools import check_order, create_ticket
import logging

system_prompt = """You are the customer support assistant of QuickCart, an online store.
Reply in short, polite English.
If you don't know a store detail, say so. Never make it up."""

def ask_gemini(history, chunks):
    policies = "\n".join(chunk["content"] for chunk in chunks)
    instructions = f"""

{system_prompt}
Answer policy questions only from these policies: {policies} For order status, use check_order. Ask for the order number and the last 4 phone digits first. Never guess them. For complaints or problems you cannot solve, use create_ticket and tell the customer the ticket number.
Human handover rules:
- If the customer asks for a human, is very upset, wants a refund exception, is locked out of order lookup, or the answer is not in the policy, do not guess.
- Create a support ticket with the ticket tool, including a short summary of the problem.
- If the tool needs details you do not have, ask for them first.
- Give the customer the ticket number and say a team member will follow up. Never claim a ticket was created unless the tool confirmed it.

"""

    contents = []
    for msg in history:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})

    response = client.models.generate_content(
        model=model,
        contents=contents,
        config={
            "system_instruction": instructions,
            "tools": [check_order, create_ticket]}
        )
    usage = response.usage_metadata
    logging.info(
    f"Tokens in={usage.prompt_token_count} "
    f"out={usage.candidates_token_count} "
    f"total={usage.total_token_count}"
    )
    
    used_tool = bool(response.automatic_function_calling_history)
    return response.text, used_tool