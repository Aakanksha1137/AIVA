import pytest
from src.chatbot.openai_client import OpenAIClient

@pytest.fixture
def openai_client():
    return OpenAIClient(api_key="test_api_key")

def test_generate_response_success(openai_client, mocker):
    mock_response = {"choices": [{"text": "Hello, how can I help you?"}]}
    mocker.patch('src.chatbot.openai_client.openai.ChatCompletion.create', return_value=mock_response)

    response = openai_client.generate_response("Hello")
    assert response == "Hello, how can I help you?"

def test_generate_response_failure(openai_client, mocker):
    mocker.patch('src.chatbot.openai_client.openai.ChatCompletion.create', side_effect=Exception("API error"))

    response = openai_client.generate_response("Hello")
    assert response is None

def test_invalid_api_key():
    with pytest.raises(ValueError):
        OpenAIClient(api_key="")