import google.generativeai as genai
from db_reader import fetch_knowledge
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "models/gemini-2.5-flash-preview-09-2025"

issue = input("Enter your software issue: ")

print("\n🤖 Analyzing issue...\n")

db_result = fetch_knowledge(issue)

context = ""
if db_result:
    context = f"""
Known Issue Found:
Root Cause: {db_result[1]}
Fix Steps: {db_result[2]}
"""
else:
    context = "No matching issue found in database."

model = genai.GenerativeModel(MODEL_NAME)

response = model.generate_content(
    f"""
You are a senior software engineer.

Use the following database context and your knowledge
to analyze the issue.

{context}

Issue:
{issue}

Provide:
1. Root cause
2. Step-by-step fix
3. Best practices
"""
)

print(response.text)
