from chromadb import Client
from chromadb.config import Settings

class ChromaDBClient:
    def __init__(self, persist_directory: str, anonymized_telemetry: bool = False):
        settings = Settings(
            persist_directory=persist_directory,
            anonymized_telemetry=anonymized_telemetry,
        )
        self.client = Client(settings=settings)

    def add_collection(self, collection_name: str, metadata: dict = None):
        return self.client.get_or_create_collection(name=collection_name, metadata=metadata)

    def add_documents(self, collection_name: str, documents: list[str], embeddings: list[list[float]], ids: list[str] = None):
        col = self.add_collection(collection_name)
        if ids is None:
            ids = [f"{collection_name}_{i}" for i in range(len(documents))]
        col.add(documents=documents, embeddings=embeddings, ids=ids)

        # Debug print
        collections = self.client.list_collections()
        for c in collections:
            print(f"📂 my collection is Collection: {c.name}")

    def get_documents(self, collection_name: str, ids: list[str]):
        col = self.client.get_collection(name=collection_name)
        return col.get(ids=ids, include=["documents", "embeddings", "metadatas"])

    def query(self, collection_name: str, query_embedding: list[float], n_results: int = 5):
        col = self.client.get_collection(name=collection_name)
        results = col.query(query_embeddings=[query_embedding], n_results=n_results)
        return results

    def delete_documents(self, collection_name: str, ids: list[str]):
        col = self.client.get_collection(name=collection_name)
        col.delete(ids=ids)
