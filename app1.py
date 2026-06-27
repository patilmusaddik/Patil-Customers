"""
Customer Support Chatbot — Streamlit Web App
----------------------------------------------
Same rule-based logic as the CLI version, wrapped in a chat-style web UI
using Streamlit so it can be deployed to Streamlit Community Cloud.
"""

import re
import difflib
import streamlit as st


# ----------------------------
# 1. Knowledge base (FAQs)
# ----------------------------
FAQ_DATA = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "good morning", "good evening"],
        "response": "Hello! Welcome to our support chat. How can I help you today?",
    },
    "order_status": {
        "patterns": ["track my order", "where is my order", "order status", "shipping status"],
        "response": "You can track your order using the tracking link sent to your email, "
                     "or share your order ID here and I'll guide you further.",
    },
    "return_policy": {
        "patterns": ["return policy", "how to return", "refund", "exchange item"],
        "response": "You can return any item within 30 days of delivery for a full refund. "
                     "Just go to 'My Orders' > 'Return Item' on our website.",
    },
    "payment_issue": {
        "patterns": ["payment failed", "payment not working", "card declined", "billing issue"],
        "response": "Sorry about that! Please check that your card details are correct and "
                     "you have sufficient balance. If the issue persists, try another payment method "
                     "or contact your bank.",
    },
    "contact_human": {
        "patterns": ["talk to agent", "human support", "speak to representative", "customer care number"],
        "response": "Sure, I'll connect you to a human agent. You can also reach us directly at "
                     "support@example.com or call 1800-123-4567.",
    },
    "business_hours": {
        "patterns": ["working hours", "open hours", "when are you open", "business hours"],
        "response": "Our support team is available Monday to Saturday, 9 AM to 8 PM.",
    },
    "thanks": {
        "patterns": ["thank you", "thanks", "appreciate it"],
        "response": "You're welcome! Is there anything else I can help you with?",
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "exit", "quit"],
        "response": "Goodbye! Have a great day. 👋",
    },
}

DEFAULT_RESPONSE = (
    "I'm sorry, I didn't quite understand that. Could you rephrase, or ask about "
    "orders, returns, payments, or business hours? You can also type 'agent' to talk to a human."
)


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()


def find_best_intent(user_input: str, threshold: float = 0.6):
    cleaned_input = clean_text(user_input)

    for intent, data in FAQ_DATA.items():
        for pattern in data["patterns"]:
            if pattern in cleaned_input or cleaned_input in pattern:
                return intent

    best_intent = None
    best_score = 0.0
    for intent, data in FAQ_DATA.items():
        for pattern in data["patterns"]:
            score = difflib.SequenceMatcher(None, cleaned_input, pattern).ratio()
            if score > best_score:
                best_score = score
                best_intent = intent

    if best_score >= threshold:
        return best_intent
    return None


def get_response(user_input: str) -> str:
    if not user_input.strip():
        return "Please type your question, and I'll do my best to help."
    intent = find_best_intent(user_input)
    if intent:
        return FAQ_DATA[intent]["response"]
    return DEFAULT_RESPONSE


# ----------------------------
# 2. Streamlit UI
# ----------------------------
st.set_page_config(page_title="Customer Support Bot", page_icon="💬")
st.title("💬 Customer Support Bot")
st.caption("Ask me about orders, returns, payments, or business hours.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! How can I help you today?"}
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input box
user_input = st.chat_input("Type your question here...")

if user_input:
    # Show user's message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Generate and show bot's reply
    reply = get_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
