import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv(".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

print("Configuration loaded", flush = True)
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
        with genai.Client(api_key=API_KEY) as client:
            response = client.models.generate_content(
                model = MODEL,
                contents= question
            )

            print("\nAssistant response:\n")
            print(response.text)
    except errors.APIError as e:
        print(f"API request failed: {e.code}")
        print(e.message)
if __name__ == "__main__":
    main()