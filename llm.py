import time
import random


PROVIDERS = [
    "Gemini",
    "Groq",
    "DeepSeek"
]


def retry_with_backoff(function, retries=3):

    for attempt in range(retries):

        try:

            return function()

        except Exception as error:

            wait = (2 ** attempt) + random.random()

            print("Retry:", error)
            print("Waiting:", round(wait, 2), "seconds")

            time.sleep(wait)

    raise Exception("Maximum retries exceeded")


def extract_with_llm(text):

    for provider in PROVIDERS:

        try:

            print("Trying provider:", provider)

            # LLM API call goes here

            return {
                "provider": provider,
                "status": "success"
            }

        except Exception as error:

            print(provider, "failed:", error)

    raise Exception("All LLM providers failed")