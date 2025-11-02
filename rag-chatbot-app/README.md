# RAG Chatbot Application

This project implements a Retrieval-Augmented Generation (RAG) based chatbot using Streamlit for the user interface, OpenAI's language model for generating responses, and ChromaDB as the vector database for storing and retrieving document embeddings.

## Project Structure

```
rag-chatbot-app
├── src
│   ├── app.py                  # Main entry point of the application
│   ├── ui
│   │   └── streamlit_ui.py     # Streamlit UI components
│   ├── chatbot
│   │   ├── rag_engine.py        # RAG engine implementation
│   │   ├── openai_client.py     # OpenAI API client
│   │   └── chromadb_client.py    # ChromaDB client
│   └── utils
│       └── helpers.py           # Utility functions
├── requirements.txt             # Project dependencies
├── .env.example                 # Environment variable template
├── .gitignore                   # Git ignore file
├── README.md                    # Project documentation
├── .github
│   └── workflows
│       └── deploy.yml           # GitHub Actions workflow for deployment
├── aws
│   ├── deployment_instructions.md # AWS deployment instructions
│   └── infrastructure_template.yaml # AWS CloudFormation template
└── tests
    ├── test_rag_engine.py       # Unit tests for RAG engine
    ├── test_openai_client.py    # Unit tests for OpenAI client
    └── test_chromadb_client.py   # Unit tests for ChromaDB client
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd rag-chatbot-app
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Copy `.env.example` to `.env` and fill in the required values, including your OpenAI API key and ChromaDB connection details.

5. **Run the application:**
   ```bash
   streamlit run src/app.py
   ```

## Features

- User-friendly interface built with Streamlit.
- Integration with OpenAI's language model for generating responses.
- Utilizes ChromaDB for efficient document retrieval and storage.
- Easily deployable on AWS with GitHub Actions integration.

## Deployment

Refer to `aws/deployment_instructions.md` for detailed instructions on deploying the application on AWS. The infrastructure can be set up using the provided CloudFormation template in `aws/infrastructure_template.yaml`. 

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.