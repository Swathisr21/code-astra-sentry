from openai import OpenAI
import os

# ⚠ Put your API key here temporarily
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


def ai_fix(code: str, error: str):

    prompt = f"""
    You are a Python debugging assistant.

    Fix the following Python code.

    Code:
    {code}

    Error:
    {error}

    Return only corrected Python code.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content