# RAG Application with Vertex AI, Groq, and Streamlit

This project is a Retrieval-Augmented Generation (RAG) application that uses Vertex AI, Groq, and Streamlit to answer questions based on a provided knowledge base.

## Features

- **Multiple Knowledge Bases:** Create and manage multiple knowledge bases from PDF, DOCX, TXT, and MD files.
- **Abstracted Components:** The application uses a modular architecture with abstracted components for embedding models, vector stores, and language models, making it easy to extend and customize.
- **Choice of Models:**
  - **Embedding Models:** Vertex AI, Hugging Face (local), and custom Qwen model on Vertex AI.
  - **Vector Stores:** ChromaDB.
  - **Language Models:** Groq and Vertex AI.
- **Web Interface:** A user-friendly web interface built with Streamlit.

## Architecture

```mermaid
graph TD
    subgraph User Interface
        A[Streamlit App]
    end

    subgraph Backend
        B[Knowledge Base Manager]
        C[Embedding Strategies]
        D[Vector Store Strategies]
        E[Language Model Strategies]
    end

    subgraph Data
        F[Uploaded Files]
        G[Vector Stores]
        H[knowledge_bases.json]
    end

    A --> B
    B --> C
    B --> D
    A --> E
    B --> F
    D --> G
    B --> H
```

## Flow Diagram

```mermaid
sequenceDiagram
    participant User
    participant "Streamlit App"
    participant "Knowledge Base Manager"
    participant "Embedding Strategy"
    participant "Vector Store Strategy"
    participant "Language Model Strategy"

    User->>"Streamlit App": Creates a new knowledge base
    "Streamlit App"->>"Knowledge Base Manager": create_knowledge_base()
    "Knowledge Base Manager"->>"Embedding Strategy": get_embeddings()
    "Knowledge Base Manager"->>"Vector Store Strategy": create_vector_store()
    "Vector Store Strategy"-->>"Knowledge Base Manager": Vector Store created
    "Knowledge Base Manager"-->>"Streamlit App": Knowledge Base created

    User->>"Streamlit App": Selects a knowledge base
    User->>"Streamlit App": Asks a question
    "Streamlit App"->>"Knowledge Base Manager": get_knowledge_base()
    "Streamlit App"->>"Vector Store Strategy": load_vector_store()
    "Streamlit App"->>"Language Model Strategy": get_llm()
    "Streamlit App"->>"Vector Store Strategy": get_retriever()
    "Vector Store Strategy"-->>"Streamlit App": Retriever
    "Streamlit App"->>"Language Model Strategy": invoke()
    "Language Model Strategy"-->>"Streamlit App": Answer
    "Streamlit App"-->>User: Displays the answer
```

## Setup

### 1. Create a Virtual Environment

It is recommended to use a virtual environment to manage the project's dependencies.

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

Install the required packages using pip:

```bash
pip install -r requirements.txt
```

### 3. Authenticate with Google Cloud

This application uses Google Cloud services (Vertex AI). To authenticate, you need to have the `gcloud` CLI installed and configured.

Run the following command to set up Application Default Credentials (ADC):

```bash
gcloud auth application-default login
```

This will open a browser window and ask you to log in to your Google account.

### 4. Set up Environment Variables

Create a `.env` file in the root of the project and add the following variables:

```
QWEN_PROJECT_ID="YOUR_PROJECT_ID"
QWEN_ENDPOINT_ID="YOUR_ENDPOINT_ID"
QWEN_LOCATION="YOUR_LOCATION"
QWEN_ENDPOINT_DOMAIN="YOUR_ENDPOINT_DOMAIN"
GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

You can use the `.env.example` file as a template.

## Running the Application

To run the application, use the following command:

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`.
