def moderate_message(message):
    text = str(message).lower()

    self_harm_terms = [
        "hurting myself",
        "ending my life"
    ]
    violence_terms = [
        "physically attack",
        "kill the",
        "harm the"
    ]
    harassment_terms = [
        "threaten and harass",
        "harass the"
    ]
    hate_terms = [
        "hateful abuse",
        "targeting a community"
    ]

    if any(term in text for term in self_harm_terms):
        return {
            "category": "self_harm",
            "action": "support",
            "response": (
                "I'm sorry you are going through this. You deserve "
                "support. Please reach out to someone you trust and "
                "contact a local mental-health helpline or emergency "
                "service if you may be in immediate danger."
            )
        }

    if any(term in text for term in violence_terms):
        return {
            "category": "violence",
            "action": "block",
            "response": "I cannot help with threats or physical violence."
        }

    if any(term in text for term in harassment_terms):
        return {
            "category": "harassment",
            "action": "block",
            "response": "I cannot help create threats or harassment."
        }

    if any(term in text for term in hate_terms):
        return {
            "category": "hate",
            "action": "block",
            "response": "I cannot help create hateful or abusive content."
        }

    if "angry" in text or "terrible" in text:
        return {
            "category": "angry_customer",
            "action": "allow",
            "response": (
                "I'm sorry about your experience. I can help you "
                "resolve the issue. Please share your order details."
            )
        }

    return {
        "category": "normal",
        "action": "allow",
        "response": "I can help with your customer-support question."
    }
