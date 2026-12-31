import os
from dotenv import load_dotenv
from fastapi.testclient import TestClient

load_dotenv()
from api import app

client = TestClient(app)
HEADERS = {"x-api-key": os.getenv("APP_API_KEY", "")}

cases = {
    "empty list": [],
    "missing content": [{"role": "user"}],
    "long message": [{"role": "user", "content": "a" * 501}],
    "long history": [
        {"role": "assistant", "content": "a" * 4001},
        {"role": "user", "content": "hi"},
    ],
}

for name, messages in cases.items():
    r = client.post("/chat", json={"messages": messages}, headers=HEADERS)
    result = "PASS" if r.status_code == 422 else f"FAIL ({r.status_code})"
    print(name, "->", result)