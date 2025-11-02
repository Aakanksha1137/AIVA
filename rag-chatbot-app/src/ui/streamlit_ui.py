import streamlit as st
import base64

# Page config
st.set_page_config(page_title="AIVA", layout="wide")

# ------------------------------
# Sidebar: Upload & Preview PDF
# ------------------------------
st.sidebar.title("Upload Document")

uploaded_file = st.sidebar.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file:
    st.sidebar.success("File uploaded successfully!")

    # Optionally: Display file details
    file_details = {
        "Filename": uploaded_file.name,
        "File size (KB)": round(len(uploaded_file.getvalue()) / 1024, 2)
    }
    st.sidebar.json(file_details)

    # Sidebar preview (download link)
    base64_pdf = base64.b64encode(uploaded_file.read()).decode("utf-8")
    pdf_display = f"""
    <iframe src="data:application/pdf;base64,{base64_pdf}" 
            width="100%" height="600" 
            style="border-radius: 8px; border: 1px solid #ddd;">
    </iframe>
    """
    st.sidebar.markdown(pdf_display, unsafe_allow_html=True)


st.title("AIVA-Artificial Intelligence Virtual Assistant")

st.markdown(
    "Upload your **PDF in the sidebar** and ask me questions about it!"
)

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

if query:
    # Append user message
    st.session_state["messages"].append({"role": "user", "content": query})

    # 🔗 Backend call goes here
    # response = pipeline.query("my_collection", query)
    # For now, we mock the bot response:
    response = "This is a placeholder response from the RAG pipeline."

    # Append bot response
    st.session_state["messages"].append({"role": "assistant", "content": response})

    # Refresh chat display
    st.experimental_rerun()
