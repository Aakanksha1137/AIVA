from typing import List
from openai_client import OpenAIClient
from chromadb_client import ChromaDBClient

class RAGEngine:
    def __init__(self, openai_client: OpenAIClient, chromadb_client: ChromaDBClient):
        self.openai_client = openai_client
        self.chromadb_client = chromadb_client

    def retrieve_documents(self, query: str) -> List[str]:
        # Query the ChromaDB for relevant documents based on the input query
        documents = self.chromadb_client.query_documents(query)
        return documents

    def generate_response(self, query: str) -> str:
        # Retrieve relevant documents
        documents = self.retrieve_documents(query)
        
        # Combine the documents into a single context
        context = "\n".join(documents)
        
        # Generate a response using the OpenAI model
        response = self.openai_client.generate_text(prompt=f"{context}\n\nUser: {query}\nAI:")
        return response

    def handle_query(self, query: str) -> str:
        # Process the user query and return the generated response
        response = self.generate_response(query)
        return response