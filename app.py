import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors
from google.genai import types
from prompts import SYSTEM_PROMPT


load_dotenv(".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")
TEMPERATURE = float(
    os.getenv("GEMINI_TEMPERATURE","0,2")
)


def main():
    print("AI-Powered IT Support Assistant")

    if not API_KEY or not MODEL:
        print("Missing API configuration.")
        return
    question = input("Describe your IT issue: ").strip()
    if not question:
        print("Please enter a valid question.")
        return
    try:
        with genai.Client(api_key=API_KEY,
                          http_options={"timeout": 30000}) as client:
            print("\n Processing your request...")
            start_time = time.perf_counter()
            response = client.models.generate_content(
                model = MODEL,
                contents= question,
                config= types.GenerateContentConfig(
                    system_instruction = SYSTEM_PROMPT,
                    temperature = TEMPERATURE
                )
            )
            latency = time.perf_counter() - start_time
            print("\nAssistant response:\n")
            print(response.text)

            print("\n---Performance Metrics ---")
            print(f"Model: {MODEL}")
            print(f"temperature: {TEMPERATURE}")
            print(f"Latency: {latency:.2f} seconds")

            usage = response.usage_metadata
            if usage:
                print(
                    f"input tokens: "
                    f"{usage.prompt_token_count}"
                )
                print(
                    f"Output tokens: "
                    f"{usage.candidates_token_count}"
                )
                print(
                    f"thinking tokens: "
                    f"{usage.thoughts_token_count}"
                )
                print(
                    f"total tokens count: "
                    f"{usage.total_token_count}"
                )
    except errors.APIError as e:
        print(f"API request failed: {e.code}")
        print(e.message)
if __name__ == "__main__":
    main()