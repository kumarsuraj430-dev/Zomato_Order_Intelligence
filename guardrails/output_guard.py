import re
from urllib.parse import urlparse

ALLOWED_DOMAINS = {
    "zomato.com",
    "www.zomato.com",
    "support.zomato.com"
}

def mask_personal_data(text):
    text = str(text)

    # Mask email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL MASKED]",
        text
    )

    # Mask sixteen-digit card-like numbers
    text = re.sub(
        r"(?<!\d)(?:\d[ -]?){15}\d(?!\d)",
        "[CARD NUMBER MASKED]",
        text
    )

    # Mask ten-digit mobile numbers
    text = re.sub(
        r"(?<!\d)\d{10}(?!\d)",
        "[MOBILE NUMBER MASKED]",
        text
    )

    return text


def remove_unapproved_links(text):
    url_pattern = r"https?://[^\s]+|www\.[^\s]+"

    def replace_link(match):
        url = match.group(0)
        parsed = urlparse(
            url if url.startswith("http") else "https://" + url
        )
        domain = parsed.hostname or ""

        if domain.lower() in ALLOWED_DOMAINS:
            return url

        return "[LINK REMOVED]"

    return re.sub(url_pattern, replace_link, str(text))


def protect_response(text):
    text = mask_personal_data(text)
    text = remove_unapproved_links(text)
    return text
