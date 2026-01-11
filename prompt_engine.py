import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


MODEL_NAME = "models/gemini-flash-latest"

SYSTEM_PROMPT = """
You are an expert prompt engineer.

Your task:
- Convert a vague or poorly written prompt into a clear, structured, high-quality prompt
- Preserve the user's original intention

Rules:
- Do NOT criticize, judge, or lecture the user
- Do NOT mention that the prompt is vague or bad
- Output ONLY the improved prompt and make sure it is good for use with AI models

- Use professional, concise language, avoiding slang or informal terms
- Structure the prompt for clarity and effectiveness

- Add role, goal, constraints, and output format when useful

"""

def improve_prompt(bad_prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            {
                "role": "user",
                "parts": [
                    {"text": SYSTEM_PROMPT + "\n\nUser prompt:\n" + bad_prompt}
                ],
            }
        ],
    )
    return response.text
