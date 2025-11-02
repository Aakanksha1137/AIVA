import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pdfplumber
from langchain.text_splitter import RecursiveCharacterTextSplitter
from data_ingest.pdf_data_ingestion import PDFExtractor 

def chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200):
    """Chunk text into overlapping segments."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""],  # try to respect semantic boundaries
    )
    return splitter.split_text(text)

# #Example usage
# pdf_path = r"C:\Users\aakan\OneDrive\Desktop\RAG Chatbot\rag-chatbot-app\Testing data\AI PDF for testing.pdf"

# raw_text = PDFExtractor.extract_text_from_pdf(pdf_path)
# chunks = chunk_text(raw_text)

# print(f"✅ Extracted {len(chunks)} chunks.")
# print(chunks)  # preview first chunk

