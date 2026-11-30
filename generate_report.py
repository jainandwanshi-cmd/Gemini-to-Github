
import time
import random
from google.genai import errors

max_retries = 5

for attempt in range(max_retries):
    try:
        response = client.models.generate_content(
            model="YOUR_EXISTING_MODEL_NAME",
            contents="YOUR_EXISTING_PROMPT"
        )
        print("Gemini API successful!")
        break

    except errors.ServerError as e:
        if e.code == 503 and attempt < max_retries - 1:
            wait_time = (2 ** attempt) + random.uniform(0, 1)
            print(
                f"Gemini server busy. "
                f"Retrying in {wait_time:.1f} seconds..."
            )
            time.sleep(wait_time)
        else:
            raise
