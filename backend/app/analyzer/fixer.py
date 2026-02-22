def suggest_fix(error: dict):

    if error["type"] == "NameError":
        return f"Declare variable '{error['variable']}' before using it."

    if error["type"] == "IndentationError":
        return "Fix indentation. Ensure consistent spaces or tabs."

    if error["type"] == "TypeError":
        return "Check variable types and function arguments."

    if error["type"] == "SyntaxError":
        return "Check syntax near the indicated line."

    return "Unable to auto-suggest fix. Please review the code."