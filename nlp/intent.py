import spacy

nlp = spacy.load("en_core_web_sm")

def detect_intent(message: str):
    message_lower = message.lower()
    keywords = {
        "order_status": ["order", "status", "track", "delivered"],
        "return": ["return", "refund"],
        "shipping": ["shipping", "address"]
    }
    for intent, words in keywords.items():
        if any(w in message_lower for w in words):
            return intent
    return "general"
