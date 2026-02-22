from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ast

app = FastAPI()

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # production lo specific URL ivvali
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CodeRequest(BaseModel):
    code: str


def auto_fix_syntax(code: str):
    """
    Very basic auto-fix logic
    Fix missing closing parenthesis
    """
    open_brackets = code.count("(")
    close_brackets = code.count(")")

    if open_brackets > close_brackets:
        missing = open_brackets - close_brackets
        code += ")" * missing

    return code


@app.post("/analyze/")
async def analyze_code(request: CodeRequest):

    code = request.code

    try:
        # Try parsing code
        ast.parse(code)

        return {
            "error_type": None,
            "severity": "Low",
            "explanation": "No syntax errors detected.",
            "suggested_fix": None,
            "patched_code": code
        }

    except SyntaxError as e:

        fixed_code = auto_fix_syntax(code)

        return {
            "error_type": "SyntaxError",
            "severity": "High",
            "explanation": str(e),
            "suggested_fix": "Add missing closing parenthesis or fix syntax.",
            "patched_code": fixed_code
        }

    except Exception as e:

        return {
            "error_type": "UnknownError",
            "severity": "Medium",
            "explanation": str(e),
            "suggested_fix": "Check your code logic.",
            "patched_code": None
        }