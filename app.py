import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors
from google.genai import types

from prompts import RAG_SYSTEM_PROMPT
from src.retrieval import KnowledgeRetriever
from src.rag import build_rag_prompt


load_dotenv(".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")
TEMPERATURE = float(
    os.getenv("GEMINI_TEMPERATURE","0,2")
)


def main():
    print("AI-Powered IT Support Assistant")
    print("RAG Mode Enabled")

    if not API_KEY or not MODEL:
        print("Missing API configuration.")
        return
    print("\nInitializing knowledge base...")
    retriever = KnowledgeRetriever()

    question = input("Describe your IT issue: ").strip()
    if not question:
        print("Please enter a valid question.")
        return
    #Retrieve relevant documents

    retrieval_start = time.perf_counter()
    results = retriever.search(
        question,
        top_k=3,
        min_score=0.30
    )
    retrieval_latency = (
        time.perf_counter() - retrieval_start
    )
    # Abstain if no relevant context is available
    if not results:
        print(
            "\nNo relevant information found"
            "in the technical knowledge base."
        )
        print("Please provide additional details.")
        print("Gemini API rquest skipped")
        return
    #Constructing the augmented prompt
    rag_prompt = build_rag_prompt(
        question,
        results
    )

    try:
        with genai.Client(api_key=API_KEY,
                          http_options={"timeout": 30000}) as client:
            print("\n Processing your request...")
            start_time = time.perf_counter()
            response = client.models.generate_content(
                model = MODEL,
                contents= rag_prompt,
                config= types.GenerateContentConfig(
                    system_instruction = RAG_SYSTEM_PROMPT,
                    temperature = TEMPERATURE
                )
            )
            generation_latency = time.perf_counter() - start_time
            print("\nAssistant response:\n")
            print(response.text)
            print("\n--- Retrieved Sources ---" )

            for index, result in enumerate(
                results, start=1
            ):
                print(
                    f"[Source {index}]"
                    f"{result['source']} | "
                    f"Similarity: {result['score']:.4f}"
                )

            print("\n---Performance Metrics ---")
            print(f"Model: {MODEL}")
            print(f"temperature: {TEMPERATURE}")
            print(f"Restrieved Chunks: {len(results)}")

            print(f"Retrieval Latency: {retrieval_latency:.2f} seconds")

            print(
                "Generation Latency: "
                f"{generation_latency:.2f} seconds"
            )
            print(
                "Retrieval + Generation: "
                f"{retrieval_latency + generation_latency:.2f} seconds"
            )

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