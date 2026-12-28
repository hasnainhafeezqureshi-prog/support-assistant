import streamlit as st
from llm import ask_gemini

st.set_page_config(page_title="Support Assistant", page_icon="🛍️")
st.title("🛍️Support Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

message = st.chat_input("How can I assist you today?")

if message:
    st.session_state.messages.append({"role": "user", "content": message})
    with st.chat_message("user"):
        st.write(message)

    with st.chat_message("assistant"):
        reply = ask_gemini(st.session_state.messages)
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})

