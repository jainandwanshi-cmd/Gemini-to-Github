import os
import time
from google import genai
from google.genai.errors import ServerError

# Connect to Gemini using your GitHub Secret
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

prompt = """
Create a clean, modern single-page HTML report summarizing 3 major trends in renewable energy.
Use clean inline CSS styling so it looks good on desktop and mobile. Return ONLY valid HTML.
"""

# Automatically retries if a model is temporarily busy (503) and falls back to lite
models_to_try = ["gemini-3.8-flash", "gemini-3.8-flash-lite"]
response = None

for model_name in models_to_try:
    for attempt in range(3):
        try:
            print(f"Trying {model_name} (attempt {attempt + 1})...")
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            break
        except ServerError as e:
            print(f"Server busy ({e}), waiting 10 seconds...")
            time.sleep(10)
    if response:
        break

if not response:
    raise RuntimeError("All models are currently overloaded. Try again later.")

# Clean markdown fences if present and save as index.html
html_content = response.text.replace("```html", "").replace("```", "").strip()

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Report generated successfully.")
