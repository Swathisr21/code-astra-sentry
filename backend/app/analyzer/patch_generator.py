import difflib

def generate_patch(old_code: str, new_code: str):

    diff = difflib.unified_diff(
        old_code.splitlines(),
        new_code.splitlines(),
        fromfile="original.py",
        tofile="fixed.py",
        lineterm=""
    )

    return "\n".join(diff)