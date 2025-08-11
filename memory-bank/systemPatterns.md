# System Patterns

## Architecture

The application will be designed with a modular and extensible architecture, centered around abstracting key components.

- **Core Application:** The main Streamlit application that orchestrates the user interface and the RAG pipeline.
- **Knowledge Base Management:** A `KnowledgeBaseManager` class is responsible for creating, loading, and persisting knowledge bases. It uses a JSON file to store metadata about each knowledge base.
- **Embedding Strategy:** An abstraction layer for embedding models. A factory or strategy pattern will be used to select and initialize the desired embedding model (e.g., Vertex AI, Hugging Face, Custom Qwen).
- **Vector Store Strategy:** An abstraction layer for vector stores. A factory or strategy pattern will be used to select and initialize the desired vector store (e.g., ChromaDB, PGVector).
- **Language Model Strategy:** An abstraction layer for language models. A factory or strategy pattern will be used to select and initialize the desired language model (e.g., Groq, Vertex AI).

## RAG Pipeline

The updated RAG pipeline will be more dynamic:

1.  **Knowledge Base Creation:**
    - The user provides a name and uploads files for a new knowledge base.
    - The `KnowledgeBaseManager` orchestrates the creation process:
      - Documents are loaded and chunked.
      - The chunks are embedded using the selected embedding model.
      - The embeddings are stored in a persistent vector store (e.g., ChromaDB on disk).
    - The knowledge base is only considered "created" after all these steps are successful.
2.  **Knowledge Base Selection:** The user selects an existing knowledge base from a dropdown list.
3.  **Chat Session:**
    - The application loads the vector store for the selected knowledge base from disk.
    - The user starts a chat session, which is linked to the selected knowledge base.
4.  **User Query:** The user enters a query.
5.  **Embed Query:** Embed the query using the same model associated with the current knowledge base.
6.  **Search:** Perform a similarity search on the vector store to find relevant document chunks _within the selected knowledge base_.
7.  **Generate Answer:** Pass the query and retrieved chunks to a language model (Vertex AI or Groq).
8.  **Display Answer:** Display the answer and its sources.

## Key Technical Decisions

- **Abstraction:** Use of abstract base classes (ABCs) or similar patterns to define clear interfaces for embedding models and vector stores. This will enforce a consistent API and make it easy to add new implementations.
- **Configuration-driven:** The selection of embedding models and vector stores will be driven by configuration settings, allowing for easy switching without code changes.
- **State Management:** Streamlit's session state will be used to manage the current knowledge base, chat history, and selected models for each user session.
- **LangChain Expression Language (LCEL):** Continue to use LCEL to compose the core RAG chain, leveraging its flexibility to connect the abstracted components.
- **Modular Codebase:** The code will be organized into distinct modules for data sources, embedding strategies, vector store strategies, language model strategies, and the main application logic.
- **Logging:** A centralized logging utility will be used to provide visibility into the application's behavior, with configurable log levels.
