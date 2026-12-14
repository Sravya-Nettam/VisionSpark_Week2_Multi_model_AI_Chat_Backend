class Conversation:
    def __init__(self, provider):
        self.provider = provider
        self.history = []

    def send_message(self, message):
        if not message.strip():
            return "Please enter a message."

        try:
            response = self.provider(message)

            if not response or not response.strip():
                return "The AI provider returned an empty response."

            self.history.append({"user": message, "assistant": response})
            return response

        except Exception as error:
            return f"Error: {error}"