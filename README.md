# QuickCart Support Assistant

AI customer support assistant for a demo online store.

**Live demo:** https://support-assistant-r7mpippdmysdutpugkjtsv.streamlit.app/

## Features
- Answers policy questions from store documents (RAG) and shows the files searched
- Checks order status after verifying the last 4 phone digits
- Creates support tickets for complaints
- Classifies each message by category and urgency
- Locks an order after 3 wrong verification attempts

## Tech Stack
Python, Gemini API, Supabase (pgvector), FastAPI, Streamlit, Vercel

## How It Works
Streamlit UI -> FastAPI backend -> Gemini + Supabase

## Run Locally
1. `pip install -r requirements.txt`
2. Run `schema.sql` in the Supabase SQL Editor
3. Create `.env` with `GEMINI_API_KEY`, `SUPABASE_URL`, `SUPABASE_KEY`, `APP_API_KEY`
4. `python ingest.py`
5. `uvicorn api:app --reload`
6. `streamlit run app.py`

## Demo Data
| Order | Phone digits |
|---|---|
| 1045 | 1234 |
| 1046 | 5678 |

## Limitations
Demo project with made-up data. No user login or message limit yet.