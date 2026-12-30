import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from llm import ask_gemini
from retriever import search
from triage import classify

app = FastAPI()

class ChatRequest(BaseModel):
    messages: list[dict]

@app.post("/chat")
def chat(request: ChatRequest, x_api_key: str = Header("")):
    if x_api_key != os.getenv("APP_API_KEY"):
        raise HTTPException(status_code=401, detail="Not allowed")
    question = request.messages[-1]["content"]
    chunks = search(question)
    reply, used_tool = ask_gemini(request.messages, chunks)
    sources = [] if used_tool else sorted({c["source"] for c in chunks})
    return {"reply": reply, "sources": sources, "ticket": classify(question)}