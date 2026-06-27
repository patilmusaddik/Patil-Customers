"""
Customer Support Chatbot
-------------------------
A simple rule-based chatbot that answers common customer queries.
No external libraries required — runs with plain Python.

How it works:
- Each "intent" has a list of trigger keywords/phrases and a response.
- When the user types something, the bot looks for the best matching
  intent based on keyword overlap (using difflib for fuzzy matching too).
- If nothing matches well, it falls back to a default "I didn't understand" reply.

You can easily extend this by adding more entries to the FAQ_DATA dictionary below.
"""

import difflib
import re


# ----------------------------
# 1. Knowledge base (FAQs)
# ----------------------------
# Each key is an "intent name", value is a dict with:
#   - "patterns": example phrases/keywords that should trigger this intent
#   - "response": the bot's reply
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

EXIT_INTENTS = {"bye"}


def clean_text(text: str) -> str:
    """Lowercase and strip punctuation for easier matching."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()


def find_best_intent(user_input: str, threshold: float = 0.6):
    """
    Find the best matching intent for the user's input.
    Uses simple substring matching first, then fuzzy matching as a fallback.
    Returns the intent name, or None if nothing matches well enough.
    """
    cleaned_input = clean_text(user_input)

    # 1. Direct substring match (fast and reliable for exact keyword hits)
    for intent, data in FAQ_DATA.items():
        for pattern in data["patterns"]:
            if pattern in cleaned_input or cleaned_input in pattern:
                return intent

    # 2. Fuzzy match fallback (handles typos / slightly different phrasing)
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
    """Return the chatbot's reply for a given user input."""
    if not user_input.strip():
        return "Please type your question, and I'll do my best to help."

    intent = find_best_intent(user_input)
    if intent:
        return FAQ_DATA[intent]["response"]
    return DEFAULT_RESPONSE


def run_chatbot():
    """Main loop: a simple command-line chat interface."""
    print("=" * 50)
    print(" Customer Support Bot — type 'quit' to exit ")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ")
        intent = find_best_intent(user_input)
        reply = get_response(user_input)
        print(f"Bot: {reply}")

        if intent in EXIT_INTENTS:
            break


if __name__ == "__main__":
    run_chatbot()
