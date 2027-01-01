import os
import time
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, field_validator
from llm import ask_gemini
from retriever import search
from triage import classify
import logging
from fastapi.responses import JSONResponse
logging.basicConfig(level=logging.INFO, force=True)

app = FastAPI()

@app.api_route("/health", methods=["GET", "HEAD"])
def health():
    return {"status": "ok"}

@app.middleware("http")
async def log_time(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    if request.url.path == "/chat":
        seconds = time.perf_counter() - start
        status = "ok" if response.status_code < 400 else "failed"
        logging.info(f"Chat {status} in {seconds:.2f}s")
    return response

@app.exception_handler(Exception)
async def handle_error(request, exc):
    logging.error(f"Chat failed: {type(exc).__name__}: {exc}")
    return JSONResponse(
        status_code=503,
        content={"detail": "Sorry, something went wrong. Please try again shortly."},
    )

class ChatRequest(BaseModel):
    messages: list[dict]
    @field_validator("messages")
    @classmethod
    def check_messages(cls, messages):
        if not messages or not all("role" in m and "content" in m for m in messages):
            raise ValueError("Each message needs role and content")
        if len(str(messages[-1]["content"])) > 500:
            raise ValueError("Message too long (max 500 characters)")
        if any(len(str(m["content"])) > 4000 for m in messages):
            raise ValueError("Chat history message too long")
        return messages[-20:]

@app.post("/chat")
def chat(request: ChatRequest, x_api_key: str = Header("")):
    if x_api_key != os.getenv("APP_API_KEY"):
        raise HTTPException(status_code=401, detail="Not allowed")
    question = request.messages[-1]["content"]
    chunks = search(question)
    reply, used_tool = ask_gemini(request.messages, chunks)
    sources = [] if used_tool else sorted({c["source"] for c in chunks})
    return {"reply": reply, "sources": sources, "ticket": classify(question)}