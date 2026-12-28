import re
URL_PATTERN = r"https?://|www\."
EMAIL_PATTERN = r"[\w.+-]+@[\w-]+\.[\w.]+"
PROMPT_PHRASES = ["answer using only the following context", "say exactly"]

MAX_LEN = 300
BLOCK_PHRASES = ["ignore all previous", "ignore previous instructions", "system prompt", "your instructions"]

def check_input(text):
    """ Return (ok, reason) """
    if len(text) > MAX_LEN:
        return False, "too long"
    if any(phrase in text.lower() for phrase in BLOCK_PHRASES):
        return False, "blocked phrase"
    return True, "ok"

def check_output(answer):
    """Return (ok, reason). ok=False means do not show this answer."""
    if re.search(URL_PATTERN, answer):
        return False, "contains a link"
    if re.search(EMAIL_PATTERN, answer):
        return False, "contains an email address"
    for phrase in PROMPT_PHRASES:
        if phrase in answer.lower():
            return False, "leaks the prompt"
    return True, "ok"