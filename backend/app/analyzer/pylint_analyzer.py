import subprocess
import tempfile

def run_pylint(code: str):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as temp:
        temp.write(code.encode())
        temp.flush()

        result = subprocess.run(
            ["pylint", temp.name, "--disable=R,C"],
            capture_output=True,
            text=True
        )

    return result.stdout