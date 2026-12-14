import os
from dotenv import load_dotenv

load_dotenv()


def get_api_key(provider):
    provider = provider.lower()

    if provider == "openai":
        key = os.getenv("OPENAI_API_KEY")
    elif provider == "gemini":
        key = os.getenv("GEMINI_API_KEY")
    else:
        raise ValueError(f"Unknown provider: {provider}")

    if not key:
        raise ValueError(
            f"Missing API key for {provider}. "
            "Please configure it in the .env file."
        )

    return key