import os
from dotenv import load_dotenv
from google import genai
from supabase import create_client
from google.genai import types

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(
    retry_options=types.HttpRetryOptions(
        attempts=3,
        initial_delay=2,
        max_delay=10,
        http_status_codes=[429, 500, 502, 503, 504],
    ))
)

db = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
model = "gemini-3.5-flash-lite"