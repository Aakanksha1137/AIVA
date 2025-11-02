import streamlit as st
import base64
import tempfile
import os
import sys

# Ensure parent path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import RAGPipeline
from chatbot.openai_client import OpenAIClient

# Page config
st.set_page_config(page_title="AIVA", layout="wide")

# ------------------------------
# Sidebar: Upload & Preview PDF
# ------------------------------
st.sidebar.title("Upload Document")
uploaded_file = st.sidebar.file_uploader("Upload a PDF", type=["pdf"])

# Initialize pipeline and OpenAI client
if "pipeline" not in st.session_state:
    st.session_state["pipeline"] = RAGPipeline(db_dir="./chroma_store")
if "openai_client" not in st.session_state:
    st.session_state["openai_client"] = OpenAIClient()
if "collection_name" not in st.session_state:
    st.session_state["collection_name"] = None

if uploaded_file:
    st.sidebar.success("File uploaded successfully!")
    file_details = {
        "Filename": uploaded_file.name,
        "File size (KB)": round(len(uploaded_file.getvalue()) / 1024, 2)
    }
    st.sidebar.json(file_details)

    # Preview PDF
    base64_pdf = base64.b64encode(uploaded_file.read()).decode("utf-8")
    pdf_display = f"""
    <iframe src="data:application/pdf;base64,{base64_pdf}" 
            width="100%" height="600" 
            style="border-radius: 8px; border: 1px solid #ddd;">
    </iframe>
    """
    st.sidebar.markdown(pdf_display, unsafe_allow_html=True)

    # Save PDF to temp file for ingestion
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_pdf_path = tmp_file.name
        print(f"Temporary PDF saved at {tmp_pdf_path}")

    # Ingest PDF (only once per upload)
    collection_name = os.path.splitext(uploaded_file.name)[0]
    if st.session_state.get("collection_name") != collection_name:
        st.session_state["pipeline"].ingest_pdf(tmp_pdf_path, collection_name)
        print(f"✅ Ingested PDF: {uploaded_file.name}")
        st.session_state["collection_name"] = collection_name
        st.sidebar.success("PDF ingested and indexed!")

st.title("AIVA-Artificial Intelligence Virtual Assistant")
st.markdown("Upload your **PDF in the sidebar** and ask me questions about it!")

# Chat history container
if "messages" not in st.session_state:
    st.session_state["messages"] = []

chat_container = st.container()
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        chat_container.markdown(f" **You:** {msg['content']}")
    else:
        chat_container.markdown(f"**Bot:** {msg['content']}")

# Query input
query = st.chat_input("Ask a question about the PDF...")

if query and st.session_state.get("collection_name"):
    st.session_state["messages"].append({"role": "user", "content": query})

    try:
        # Get top relevant chunks from vector DB
        results = st.session_state["pipeline"].query(
            st.session_state["collection_name"], query, top_k=3
        )
        # Extract relevant context
        context_chunks = results.get("documents", [])
        # Flatten if needed
        flat_chunks = [chunk for sublist in context_chunks for chunk in (sublist if isinstance(sublist, list) else [sublist])]
        context_text = "\n---\n".join(flat_chunks)
        # Extract relevant context
        # context_chunks = [doc for doc in results.get("documents", [])]
        # context_text = "\n---\n".join(context_chunks)

        # Compose prompt for LLM
        prompt = (
            f"You are an expert assistant. Use the following context from a PDF to answer the user's question.\n"
            f"Context:\n{context_text}\n\n"
            f"Question: {query}\n"
            f"Please cite the source chunk if possible."
        )

        # Get LLM response
        response = st.session_state["openai_client"].generate_response(prompt)

        st.session_state["messages"].append({"role": "assistant", "content": response})
        st.rerun()()
    except Exception as e:
        st.session_state["messages"].append({"role": "assistant", "content": f"Error: {e}. Please make sure the PDF is ingested and try again."})
        st.rerun()
elif query:
    st.session_state["messages"].append({"role": "assistant", "content": "Please upload and ingest a PDF first."})
    st.rerun()


# todo
"""
ui improvements
- better chat history (scrollable, timestamps) 
- loading spinners during ingestion and response generation
- error handling for file upload, ingestion, and querying
- improve prompt with better context formatting
- add option to select number of context chunks to retrieve
- option to clear chat history
- option to re-ingest the same PDF (update collection)
- better styling ui
- try to get source chunk citations working
- try to answer only from context chunks and avoid in general questions
- change collection name to something unique per upload (timestamp?)
- add embedding model selection
- optimize chunk size and overlap for better retrieval
- change LLM model
- add option to select LLM model

"""