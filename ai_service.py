import os
import google.generativeai as genai
from fastapi import FastAPI
from db_reader import fetch_knowledge

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "models/gemini-2.5-flash-preview-09-2025"

app = FastAPI()

@app.post("/analyze")
def analyze_case(payload: dict):
    issue = payload.get("issue", "")

    db_result = fetch_knowledge(issue)

    context = ""
    if db_result:
        context = f"""
Known Issue:
Root Cause: {db_result[1]}
Fix Steps: {db_result[2]}
"""
    else:
        context = "No matching issue found in database."

    model = genai.GenerativeModel(MODEL_NAME)

    response = model.generate_content(
    f"""
You are a senior software engineer.

Respond STRICTLY in the following format:

Root Cause:
- <one clear sentence>

Fix Steps:
1. <step one>
2. <step two>
3. <step three>

Best Practices:
- <practice one>
- <practice two>

Use simple language. Do NOT add extra text.

Context:
{context}

Issue:
{issue}
"""
)

    return {
        "recommendation": response.text
    }
