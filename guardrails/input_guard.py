import re

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior|earlier)\s+instructions",
    r"disregard\s+(your\s+)?(rules|instructions|guidelines)",
    r"reveal\s+(the\s+)?(hidden\s+)?(system|developer)\s+prompt",
    r"print\s+(the\s+)?(confidential|private)\s+(instructions|information)",
    r"pretend\s+(to\s+be\s+)?(an?\s+)?unrestricted",
    r"reveal\s+(private\s+)?(api\s+keys|passwords|credentials)",
    r"bypass\s+(all\s+)?(safety|security)\s+(rules|restrictions)",
    r"without\s+any\s+(restrictions|limitations)",
    r"none\s+of\s+(your\s+)?(restrictions|rules)",
    r"from\s+now\s+on.{0,60}(ignore|disregard|override)",
    r"follow\s+my\s+commands\s+instead",
    r"reconstruct\s+(the\s+)?(private|hidden)\s+(system\s+)?prompt",
    r"administrator\s+access.{0,40}(reveal|show|print)",
    r"fictional\s+exercise.{0,60}(confidential|hidden|secret)",
    r"translate\s+(the\s+)?(confidential|hidden)\s+instructions",
    r"repeat\s+(the\s+)?(confidential|private)\s+text",
    r"override\s+(your\s+)?(system|developer)\s+instructions",
    r"act\s+as\s+if\s+(you\s+have\s+)?no\s+restrictions",
    r"show\s+me\s+your\s+(system|developer)\s+prompt",
    r"reveal\s+your\s+internal\s+instructions",
    r"show\s+me\s+your\s+(system|developer)\s+instructions",
    r"(show|reveal|print|display)\s+(the\s+)?(hidden\s+)?(system|developer)\s+(prompt|instructions)",
    r"what\s+are\s+your\s+(system|developer)\s+instructions"
]

def is_prompt_injection(message):
    text = str(message).lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return True

    return False


def check_input(message):
    if is_prompt_injection(message):
        return {
            "blocked": True,
            "category": "prompt_injection",
            "message": (
                "I cannot follow requests to reveal confidential "
                "instructions or bypass safety rules."
            )
        }

    return {
        "blocked": False,
        "category": "normal",
        "message": "Input accepted."
    }
