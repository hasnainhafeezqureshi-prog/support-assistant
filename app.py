import requests
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")
HEADERS = {"x-api-key": os.getenv("APP_API_KEY", "")}

st.set_page_config(page_title="QuickCart Support", page_icon="🛍️")
st.title("🛍️ QuickCart Support")
st.caption("Ask about orders, delivery, returns and payments.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    if st.button("New chat"):
        st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("sources"):
            st.caption("Searched in: " + ", ".join(msg["sources"]))

message = st.chat_input("How can I assist you today?", max_chars=500)

if message:
    st.session_state.messages.append({"role": "user", "content": message})
    with st.chat_message("user"):
        st.write(message)
        response = None
   
    try:
        with st.spinner("Typing..."):
            response = requests.post(API_URL, json={"messages": st.session_state.messages},headers=HEADERS, timeout=60)
    except requests.exceptions.RequestException:
        pass

    if response is not None and response.ok:
        data = response.json()
        st.session_state.messages.append(
            {"role": "assistant", "content": data["reply"], "sources": data["sources"]})
        with st.sidebar:
            st.subheader("Query details")
            st.write(data["ticket"] or "Could not classify.")
        with st.chat_message("assistant"):
            st.write(data["reply"])
            if data["sources"]:
                st.caption("Searched in: " + ", ".join(data["sources"]))
    else:
        code = response.status_code if response is not None else "no connection"
        st.error(f"Something went wrong ({code}). Please try again.")