# Tech Context

## Technologies Used

- **Frontend:** Streamlit
- **Backend:** Python 3.9+
- **LLM Providers:**
  - `langchain-google-vertexai`: For Vertex AI models.
  - `langchain-groq`: For Groq models.
- **Embeddings:**
  - `langchain-google-vertexai`: For Vertex AI embeddings.
  - `langchain-community` and `sentence-transformers`: for Hugging Face local embeddings.
  - `google-cloud-aiplatform`: For invoking the custom Qwen model on Vertex AI.
- **Vector Stores:**
  - `chromadb`: For the default vector store.
  - `langchain-postgres` and `psycopg2-binary`: For future integration with `pgvector`.
- **Document Loading:**
  - `pypdf`: For PDF documents.
  - `docx2txt`: For DOCX documents.
  - `unstructured`: For MD and TXT documents.

## Development Setup

1.  **Python Environment:** Create a virtual environment with Python 3.9 or higher.
2.  **Install Dependencies:** Install the required packages using pip:
    ```bash
    pip install streamlit langchain langchain-google-vertexai langchain-groq chromadb pypdf docx2txt unstructured sentence-transformers google-cloud-aiplatform langchain-community langchain-postgres psycopg2-binary
    ```
3.  **API Keys:** Set up API keys for Google Cloud (for Vertex AI) and Groq as environment variables.

## Custom Vertex AI Endpoint (Qwen)

- **Endpoint ID:** `95050581197979648`
- **Project ID:** `596124814370`
- **Location:** `me-central2`
- **Endpoint Domain:** `95050581197979648.me-central2-596124814370.prediction.vertexai.goog`
- **Invocation:** The `google-cloud-aiplatform` library is used to call the custom endpoint. The `aiplatform.init()` function must be called before making any predictions. The `PredictionServiceClient` must be initialized with the dedicated endpoint domain. The instances must be formatted using `google.protobuf.json_format.ParseDict` and passed to the `predict` method.
- **Current Issue:** The application is currently experiencing a `MethodNotImplemented: 501` error when calling the custom endpoint. The `curl` command works, but the Python code does not, even though they seem to be doing the same thing. This issue needs to be investigated further.

## Technical Constraints

- The application requires an internet connection to access the Vertex AI and Groq APIs.
- The performance of the application will depend on the speed of the LLM and embedding models, as well as the size of the knowledge base.
- When using ChromaDB, the size of the vector store is limited by the available RAM.
- Local embedding models will consume significant CPU/GPU resources.

## Dependencies

- `streamlit`: For building the web interface.
- `langchain`: The core framework for building the RAG pipeline.
- `langchain-google-vertexai`: For integrating with Google Vertex AI.
- `langchain-groq`: For integrating with Groq.
- `langchain-community`: For community-contributed components, including Hugging Face integrations.
- `chromadb`: For the vector store.
- `pypdf`: For loading and parsing PDF documents.
- `docx2txt`: For parsing DOCX documents.
- `unstructured`: For parsing MD and TXT documents.
- `sentence-transformers`: For running local embedding models.
- `google-cloud-aiplatform`: For making predictions against custom Vertex AI endpoints.
- `langchain-postgres` and `psycopg2-binary`: For future integration with `pgvector`.

## Tool Usage Patterns

- **LangChain Expression Language (LCEL):** The RAG chain should be constructed using LCEL for clarity and composability.
- **Environment Variables:** API keys and other configuration should be managed through environment variables, not hardcoded in the source code.
- **Modular Design:** The code should be organized into logical modules (e.g., for data loading, vector store management, and the RAG chain itself).
