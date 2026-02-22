import re

def parse_traceback(trace: str):

    if "NameError" in trace:
        match = re.search(r"name '(.*)' is not defined", trace)
        if match:
            return {
                "type": "NameError",
                "variable": match.group(1)
            }

    if "IndentationError" in trace:
        return {
            "type": "IndentationError"
        }

    if "TypeError" in trace:
        return {
            "type": "TypeError"
        }

    return {
        "type": "UnknownError"
    }