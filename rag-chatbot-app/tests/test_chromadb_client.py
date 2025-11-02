import pytest
from src.chatbot.chromadb_client import ChromaDBClient

@pytest.fixture
def chromadb_client():
    client = ChromaDBClient()
    yield client
    client.close()

def test_store_embedding(chromadb_client):
    document_id = "test_doc"
    embedding = [0.1, 0.2, 0.3]
    result = chromadb_client.store_embedding(document_id, embedding)
    assert result is True

def test_retrieve_embedding(chromadb_client):
    document_id = "test_doc"
    embedding = [0.1, 0.2, 0.3]
    chromadb_client.store_embedding(document_id, embedding)
    retrieved_embedding = chromadb_client.retrieve_embedding(document_id)
    assert retrieved_embedding == embedding

def test_retrieve_nonexistent_embedding(chromadb_client):
    document_id = "nonexistent_doc"
    retrieved_embedding = chromadb_client.retrieve_embedding(document_id)
    assert retrieved_embedding is None