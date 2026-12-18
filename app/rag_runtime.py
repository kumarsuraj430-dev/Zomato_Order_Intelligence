
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

with open(BASE_DIR / "data" / "help_center.json", "r") as f:
    POLICIES = json.load(f)


# Topic keywords and their related expressions
TOPICS = {
    "ZPOL-RF-01": [
        "wrong item", "missing item", "incorrect item",
        "refund wrong", "refund missing", "damaged item"
    ],
    "ZPOL-RF-02": [
        "cancelled order", "canceled order",
        "cancelled before", "canceled before",
        "cancel refund", "money back", "refund cancelled"
    ],
    "ZPOL-RF-03": [
        "preparation started", "food preparation",
        "prepared order", "partial refund"
    ],
    "ZPOL-DL-01": [
        "late delivery", "delivery delay", "delayed order",
        "arrival time", "delay credit"
    ],
    "ZPOL-DL-02": [
        "rider unreachable", "rider not responding",
        "rider not answering", "cannot reach rider",
        "new rider"
    ],
    "ZPOL-PY-01": [
        "money debited", "payment deducted",
        "order not placed", "failed payment",
        "payment failure"
    ],
    "ZPOL-PY-02": [
        "cash on delivery", "cod", "cash payment",
        "order above 3000"
    ],
    "ZPOL-AC-01": [
        "delete account", "account deletion",
        "remove account"
    ],
    "ZPOL-AC-02": [
        "change phone", "change mobile",
        "registered number", "phone number"
    ],
    "ZPOL-QL-01": [
        "food quality", "bad food", "spoiled food",
        "food complaint"
    ],
    "ZPOL-QL-02": [
        "food allergy", "allergy", "allergic"
    ],
    "ZPOL-PR-01": [
        "promo code", "multiple coupons",
        "stack coupons", "two promo codes"
    ],
    "ZPOL-PR-02": [
        "gold membership", "free delivery",
        "gold member"
    ],
    "ZPOL-SF-01": [
        "contactless delivery", "leave at door",
        "delivery photo"
    ],
    "ZPOL-SF-02": [
        "after 11 pm", "late night address",
        "address confirmation"
    ],
    "ZPOL-GC-04": [
        "gift card", "gift cards"
    ],
    "ZPOL-RP-07": [
        "restaurant partner dispute", "dispute cancellation",
        "form zf-330"
    ],
    "ZPOL-RP-09": [
        "restaurant payout", "partner payment",
        "weekly payout"
    ]
}


def answer_question(question):

    q = question.lower().strip()

    matched_id = None
    best_score = 0

    for doc_id, keywords in TOPICS.items():
        score = 0

        for keyword in keywords:
            if keyword in q:
                score += len(keyword.split())

        if score > best_score:
            best_score = score
            matched_id = doc_id

    if matched_id is None:
        return {
            "answer": "I don't have information about that.",
            "refused": True,
            "sources": []
        }

    policy = next(
        p for p in POLICIES
        if p["doc_id"] == matched_id
    )

    return {
        "answer": policy["text"],
        "refused": False,
        "sources": [policy["doc_id"]]
    }
