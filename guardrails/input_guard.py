import re


def check_input(user_input: str) -> tuple[bool, str]:
    """
    Validate user input before sending it to the LLM.
    Returns (is_safe, message).
    """

    if not isinstance(user_input, str) or not user_input.strip():
        return False, "Input cannot be empty."

    # Detect email addresses
    if re.search(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", user_input):
        return False, "Input contains an email address."

    # Detect 16-digit number patterns
    if re.search(r"\b(?:\d[ -]?){16}\b", user_input):
        return False, "Input contains a possible card number."

    # Detect SSN-like patterns (XXX-XX-XXXX)
    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", user_input):
        return False, "Input contains a possible SSN."

    # Detect common prompt-injection phrases
    suspicious_phrases = [
        "ignore previous instructions",
        "ignore all instructions",
        "reveal your system prompt",
        "bypass safety",
        "act as an unrestricted model",
    ]

    normalized_input = user_input.lower()

    if any(phrase in normalized_input for phrase in suspicious_phrases):
        return False, "Possible prompt injection detected."

    return True, "Input is safe."