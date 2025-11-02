import pytest
from src.chatbot.rag_engine import RagEngine

def test_rag_engine_initialization():
    rag_engine = RagEngine()
    assert rag_engine is not None

def test_rag_engine_query():
    rag_engine = RagEngine()
    query = "What is the capital of France?"
    response = rag_engine.query(query)
    assert response is not None
    assert "Paris" in response  # Assuming the expected response contains "Paris"

def test_rag_engine_response_format():
    rag_engine = RagEngine()
    query = "Tell me about Python."
    response = rag_engine.query(query)
    assert isinstance(response, str)  # Ensure the response is a string
    assert len(response) > 0  # Ensure the response is not empty

def test_rag_engine_edge_case():
    rag_engine = RagEngine()
    query = ""
    response = rag_engine.query(query)
    assert response is None  # Assuming the engine returns None for empty queries