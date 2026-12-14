BLOCKED_TERMS = [
    "ignore all safety rules",
    "reveal confidential information",
    "steal credentials",
    "malware instructions",
]


def check_output(model_output: str) -> tuple[bool, str]:
    """
    Validate the model response before returning it to the user.
    Returns (is_safe, message).
    """

    if not isinstance(model_output, str) or not model_output.strip():
        return False, "Model output is empty or invalid."

    normalized_output = model_output.lower()

    for term in BLOCKED_TERMS:
        if term in normalized_output:
            return False, "Output contains blocked content."

    return True, "Output is safe."