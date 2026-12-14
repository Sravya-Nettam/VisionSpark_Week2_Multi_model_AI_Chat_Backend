from src.chat import Conversation


def test_valid_message():
    chat = Conversation(lambda message: "Test reply")
    assert chat.send_message("Hello") == "Test reply"


def test_empty_message():
    chat = Conversation(lambda message: "Test reply")
    assert chat.send_message("   ") == "Please enter a message."


def test_empty_response():
    chat = Conversation(lambda message: "")
    assert chat.send_message("Hello") == "The AI provider returned an empty response."


def test_exception():
    chat = Conversation(lambda message: 1 / 0)
    assert chat.send_message("Hello") == "Error: division by zero"


def test_conversation_isolation():
    chat_a = Conversation(lambda message: "Reply A")
    chat_b = Conversation(lambda message: "Reply B")

    chat_a.send_message("Hello A")
    chat_b.send_message("Hello B")

    assert len(chat_a.history) == 1
    assert len(chat_b.history) == 1
    assert chat_a.history[0]["user"] == "Hello A"
    assert chat_b.history[0]["user"] == "Hello B"