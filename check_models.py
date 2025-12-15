import google.generativeai as genai

genai.configure(api_key="AIzaSyBf76b5fN0udeL5uGNa_PtwFyHvxHSXLLw")

models = genai.list_models()

for m in models:
    if "generateContent" in m.supported_generation_methods:
        print(m.name)
