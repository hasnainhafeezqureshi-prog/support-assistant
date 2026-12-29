import streamlit as st
from llm import ask_gemini
from triage import classify
from retriever import search

st.set_page_config(page_title="Support Assistant", page_icon="🛍️")
st.title("🛍️Support Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if "sources" in msg:
            st.caption("Searched in: " + ", ".join(msg["sources"]))

message = st.chat_input("How can I assist you today?")

if message:
    st.session_state.messages.append({"role": "user", "content": message})
    with st.chat_message("user"):
        st.write(message)

    ticket = classify(message)
    with st.sidebar:
        st.subheader("Ticket Details")
        if ticket:
            st.write(f"Category: {ticket.category}")
            st.write(f"Urgency: {ticket.urgency}")
            st.write(f"Order number: {ticket.order_number or 'Not given'}")
        else:
            st.write("Could not classify this message.")

    with st.chat_message("assistant"):
        chunks = search(message)
        reply = ask_gemini(st.session_state.messages, chunks)
        st.write(reply)
        sources = sorted({chunk["source"] for chunk in chunks})
        st.caption("Searched in: " + ", ".join(sources))
        st.session_state.messages.append({"role": "assistant", "content": reply, "sources": sources})

