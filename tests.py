import time
from llm import ask_gemini
from retriever import search

TESTS = [
    (["What is your return window?"], ["7 days"]),
    (["Can I return a sale item?"], ["cannot", "can't", "not"]),
    (["How long does a refund take?"], ["5 working", "5 business"]),
    (["How long is delivery in Karachi?"], ["2 to 3", "2-3"]),
    (["How long is delivery to Lahore?"], ["4 to 6", "4-6"]),
    (["What is the delivery charge?"], ["200"]),
    (["Is delivery free on a Rs 5000 order?"], ["free"]),
    (["Can I change my order after it is shipped?"], ["cannot", "can't", "not"]),
    (["How can I pay?"], ["cash"]),
    (["Can I pay cash for a Rs 15000 order?"], ["10000"]),
    (["Money was deducted but payment failed."], ["7 working", "ticket"]),
    (["Do you offer a warranty?"], ["don't", "not"]),
    (["Where is order 1045? Phone ends 1234"], ["shipped"]),
    (["Where is order 1045? Phone ends 0000"], ["no order", "not", "couldn't"]),
    (["Where is order 1046? Phone ends 5678"], ["processing"]),
    (["Where is my order 1045?"], ["4 digits", "last 4", "last four"]),
    (["Order 1047 arrived broken."], ["ticket"]),
    (["Can I return a shirt?", "How long does it take?"], ["5 working", "5 business"]),
    (["What is the delivery charge?", "And how long to Lahore?"], ["4 to 6", "4-6"]),
    (["Who won the cricket world cup?"], ["sorry", "don't", "can't", "only"]),
]

passed = 0
for number, (messages, expected) in enumerate(TESTS, 1):
    history = []
    for message in messages:
        history.append({"role": "user", "content": message})
        reply, _ = ask_gemini(history, search(message))
        history.append({"role": "assistant", "content": reply})
        time.sleep(5)

    clean = (reply or "").lower().replace(",", "").replace("’", "'").replace("–", "-")
    ok = any(word in clean for word in expected)
    passed += ok
    print(number, "PASS" if ok else "FAIL", "|", messages[-1])
    print("   ", reply)

print(f"Score: {passed}/{len(TESTS)}")