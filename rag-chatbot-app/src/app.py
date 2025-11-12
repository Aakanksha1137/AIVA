import os
import sys
import dotenv
dotenv.load_dotenv()
# from altair import sample
import pdfplumber
from langchain.text_splitter import RecursiveCharacterTextSplitter
from chromadb import Client
from chromadb.config import Settings
from data_ingest.pdf_data_ingestion import PDFExtractor
from data_ingest.chunking import chunk_text
from chatbot.chromadb_client import ChromaDBClient
from openai import OpenAI 

# Ensure parent path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

class RAGPipeline:
    def __init__(self, db_dir: str):
        self.db = ChromaDBClient(persist_directory=db_dir)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) 

    def generate_embedding(self, text: str):
        """Generate embedding using OpenAI embedding model"""
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            # model="text-embedding-ada-002",
            input=text
        )
        return response.data[0].embedding

    def ingest_pdf(self, pdf_path: str, collection_name: str):
        """Extract from PDF, chunk it, embed using OpenAI, store in ChromaDB"""
        raw_text = PDFExtractor.extract_text_from_pdf(pdf_path)
        chunks = chunk_text(raw_text)

        embeddings = [self.generate_embedding(chunk) for chunk in chunks]
        print(f"Generated {len(embeddings)} embeddings for {len(chunks)} chunks.")

        ids = [f"{collection_name}_{i}" for i in range(len(chunks))]

        self.db.add_documents(
            collection_name=collection_name,
            documents=chunks,
            embeddings=embeddings,
            ids=ids
        )

        print(f"Ingested {len(chunks)} chunks into collection {collection_name}")

    def query(self, collection_name: str, query_str: str, top_k: int = 3):
        """Retrieve relevant chunks"""
        q_embedding = self.generate_embedding(query_str)
        result = self.db.query(
            collection_name=collection_name,
            query_embedding=q_embedding,
            n_results=top_k
        )
        return result

# if __name__ == "__main__":
#     pipeline = RAGPipeline(db_dir="./chroma_store")
#     pipeline.ingest_pdf(r"C:\Users\aakan\OneDrive\Desktop\RAG Chatbot\rag-chatbot-app\Testing data\AI_PDF_for_testing.pdf", "my_collection")
#     res = pipeline.query("my_collection", "What is the summary of the PDF?", top_k=3)
#     print(res)

# If we want to use open-source embeddings instead of OpenAI embeddings, we can use the following code:
# import os
# import sys
# from altair import sample
# import pdfplumber
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from sentence_transformers import SentenceTransformer  # open-source embeddings
# from chromadb import Client
# from chromadb.config import Settings
# from data_ingest.pdf_data_ingestion import PDFExtractor
# from data_ingest.chunking import chunk_text
# from chatbot.chromadb_client import ChromaDBClient
# # Ensure parent path for imports
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# class RAGPipeline:
#     def __init__(self, db_dir: str, embedding_model_name: str = "all-MiniLM-L6-v2"):
#         self.db = ChromaDBClient(persist_directory=db_dir)
#         self.embedding_model = SentenceTransformer(embedding_model_name)

#     def ingest_pdf(self, pdf_path: str, collection_name: str):
#         raw_text = PDFExtractor.extract_text_from_pdf(pdf_path)
#         chunks = chunk_text(raw_text)
#         embeddings = self.embedding_model.encode(chunks, convert_to_numpy=True).tolist()
#         print(f"Generated {len(embeddings)} embeddings for {len(chunks)} chunks.")
#         # print(f"these are my embeddings {embeddings}")
#         ids = [f"{collection_name}_{i}" for i in range(len(chunks))]

#         self.db.add_documents(collection_name=collection_name,
#                               documents=chunks,
#                               embeddings=embeddings,
#                               ids=ids)
        
#         print(f"Ingested {len(chunks)} chunks into collection {collection_name}")
#         # sample = self.db.get_documents("my_collection", ids=["my_collection_15"])
#         # print(sample)


#     def query(self, collection_name: str, query_str: str, top_k: int = 3):
#         q_embedding = self.embedding_model.encode(query_str).tolist()
#         result = self.db.query(collection_name=collection_name, query_embedding=q_embedding, n_results=top_k)
#         return result

# Usage
# if __name__ == "__main__":
#     pipeline = RAGPipeline(db_dir="./chroma_store")
#     pipeline.ingest_pdf(r"C:\Users\aakan\OneDrive\Desktop\RAG Chatbot\rag-chatbot-app\Testing data\AI PDF for testing.pdf", "my_collection")
#     res = pipeline.query("my_collection", "What is the summary of the PDF?", top_k=3)
#     print(res)

