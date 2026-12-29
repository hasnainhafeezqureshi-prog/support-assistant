from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
model = "gemini-3.5-flash-lite"
system_prompt = """You are the customer support assistant of QuickCart, an online store.
Reply in short, polite English.
If you don't know a store detail, say so. Never make it up."""

def ask_gemini(history, chunks):
    from tools import check_order, create_ticket
    policies = "\n".join(chunk["content"] for chunk in chunks)
    instructions = f"""{system_prompt}
Answer policy questions only from these policies: {policies} For order status, use check_order. Ask for the order number and the last 4 phone digits first. Never guess them. For complaints or problems you cannot solve, use create_ticket and tell the customer the ticket number."""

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
    return response.text