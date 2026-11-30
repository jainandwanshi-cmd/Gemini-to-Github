import os
from google import genai

# 1. Connect to Gemini using the secret stored in GitHub
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 2. Ask Gemini to generate an HTML report
prompt = """
Create a clean, modern single-page HTML report summarizing 3 major trends in renewable energy.
Use clean inline CSS styling so it looks good on desktop and mobile. Return ONLY valid HTML.
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
)

# 3. Clean up markdown code fences if Gemini includes them
html_content = response.text.replace("```html", "").replace("```", "").strip()

# 4. Save the output to index.html
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Report generated successfully.")
