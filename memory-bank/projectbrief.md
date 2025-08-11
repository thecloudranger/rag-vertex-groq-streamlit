# Project Brief

## Core Requirements

- **Purpose:** To create a RAG (Retrieval-Augmented Generation) application using Vertex AI, Groq, and Streamlit.
- **Functionality:**
  - The application should allow users to ask questions and receive answers based on a provided knowledge base.
  - Support for multiple knowledge bases, created from PDF, DOCX, TXT, and MD files.
  - Ability to connect a knowledge base to a chat session.
- **Technology Stack:**
  - **Frontend:** Streamlit
  - **Backend:** Python
  - **LLM Providers:** Vertex AI, Groq
  - **Embeddings:** Abstracted embedding models supporting:
    - Vertex AI Text Embedding Model
    - Hugging Face Sentence Transformers (local)
    - Custom Vertex AI Endpoint (Qwen)
  - **Vector Store:** Abstracted vector store supporting:
    - ChromaDB
    - PostgreSQL (pgvector)

## Goals

- **Initial:** Build a functional prototype that demonstrates the core RAG pipeline.
- **Long-term:** Create a robust and extensible framework for building RAG applications with different components.
