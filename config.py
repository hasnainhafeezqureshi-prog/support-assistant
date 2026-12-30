import os
from dotenv import load_dotenv
from google import genai
from supabase import create_client

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
db = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
model = "gemini-3.5-flash-lite"