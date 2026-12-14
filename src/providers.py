from openai import OpenAI
from google import genai

from src.config import get_api_key


def get_provider(provider_name):
    provider_name = provider_name.lower()

    if provider_name == "openai":
        client = OpenAI(api_key=get_api_key("openai"))

        def generate(message):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": message}]
            )
            return response.choices[0].message.content

        return generate

    elif provider_name == "gemini":
        client = genai.Client(api_key=get_api_key("gemini"))

        def generate(message):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=message
            )
            return response.text

        return generate

    else:
        raise ValueError(f"Unknown provider: {provider_name}")