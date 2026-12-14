import asyncio
from src.streaming import collect_stream, interrupted_stream


def test_normal_stream():
    result = asyncio.run(collect_stream())
    assert result == "Hello from AI!"


def test_interrupted_stream():
    result = asyncio.run(interrupted_stream())
    assert result == "Hello "