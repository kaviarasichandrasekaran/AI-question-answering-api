from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


import time

def generate_answer(question: str):
    start_time = time.perf_counter()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
    )

    end_time = time.perf_counter()

    generation_time = end_time - start_time

    return response.text, generation_time