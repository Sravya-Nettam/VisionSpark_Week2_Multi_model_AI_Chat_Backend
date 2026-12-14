from src.providers import get_provider
from src.chat import Conversation


def main():
    print("Multi-Model AI Chat Backend")
    print("Available providers: OpenAI, Gemini")

    provider_name = input("Choose provider: ").strip().lower()

    try:
        provider = get_provider(provider_name)
        chat = Conversation(provider)

        print("\nChat started! Type 'exit' to quit.")

        while True:
            message = input("\nYou: ")

            if message.strip().lower() == "exit":
                print("Chat ended.")
                break

            response = chat.send_message(message)
            print("AI:", response)

    except ValueError as error:
        print("Configuration Error:", error)


if __name__ == "__main__":
    main()