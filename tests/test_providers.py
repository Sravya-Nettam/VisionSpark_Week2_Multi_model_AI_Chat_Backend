import pytest
from unittest.mock import patch

from src.config import get_api_key
from src.providers import get_provider


def test_unknown_provider():
    with pytest.raises(ValueError, match="Unknown provider"):
        get_provider("claude")


def test_missing_openai_key():
    with patch.dict("os.environ", {"OPENAI_API_KEY": ""}):
        with pytest.raises(ValueError, match="Missing API key"):
            get_api_key("openai")


def test_missing_gemini_key():
    with patch.dict("os.environ", {"GEMINI_API_KEY": ""}):
        with pytest.raises(ValueError, match="Missing API key"):
            get_api_key("gemini")