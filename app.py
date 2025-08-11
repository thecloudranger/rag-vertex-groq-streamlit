import streamlit as st
import logging
from src.utils.logger import get_logger
from src.core.knowledge_base_manager import KnowledgeBaseManager
from src.strategies.vertex_ai_embedding_strategy import VertexAIEmbeddingStrategy
from src.strategies.hugging_face_embedding_strategy import HuggingFaceEmbeddingStrategy
from src.strategies.qwen_embedding_strategy import QwenEmbeddingStrategy
from src.strategies.chroma_db_strategy import ChromaDBStrategy
from src.strategies.vertex_ai_llm_strategy import VertexAILLMStrategy
from src.strategies.groq_llm_strategy import GroqLLMStrategy
from src.config import (
    QWEN_PROJECT_ID,
    QWEN_ENDPOINT_ID,
    QWEN_LOCATION,
    QWEN_ENDPOINT_DOMAIN,
    GROQ_API_KEY,
)

# --- App Configuration ---
st.set_page_config(page_title="RAG Chat", layout="wide")

# --- Logger ---
log_level = st.sidebar.selectbox("Log Level", ("INFO", "DEBUG"), key="log_level_chat")
log_level = logging.DEBUG if log_level == "DEBUG" else logging.INFO
logger = get_logger(__name__, level=log_level)

# --- Knowledge Base Manager ---
kb_manager = KnowledgeBaseManager(logger)

# --- Sidebar ---
st.sidebar.title("Chat Configuration")

# --- Knowledge Base Selection ---
available_kbs = kb_manager.list_knowledge_bases()
if available_kbs:
    selected_kb = st.sidebar.selectbox("Select Knowledge Base", available_kbs)
    st.session_state.selected_kb = selected_kb
else:
    st.sidebar.info(
        "No knowledge bases available. Please create one on the 'Manage Knowledge Bases' page."
    )
    st.session_state.selected_kb = None

# --- Model Selection ---
llm_option = st.sidebar.selectbox(
    "Choose Language Model", ("Groq", "Vertex AI"), key="llm_option"
)

# --- Main Content ---
st.title("RAG Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not st.session_state.selected_kb:
        st.warning("Please select a knowledge base first.")
    else:
        with st.spinner("Thinking..."):
            selected_kb_name = st.session_state.selected_kb
            kb_info = kb_manager.get_knowledge_base(selected_kb_name)

            # --- Embedding Strategy ---
            if kb_info["embedding_strategy"] == "VertexAIEmbeddingStrategy":
                embedding_strategy = VertexAIEmbeddingStrategy()
            elif kb_info["embedding_strategy"] == "HuggingFaceEmbeddingStrategy":
                embedding_strategy = HuggingFaceEmbeddingStrategy()
            else:  # Qwen
                embedding_strategy = QwenEmbeddingStrategy(
                    project_id=QWEN_PROJECT_ID,
                    endpoint_id=QWEN_ENDPOINT_ID,
                    location=QWEN_LOCATION,
                    endpoint_domain=QWEN_ENDPOINT_DOMAIN,
                )

            # --- Vector Store Strategy ---
            if kb_info["vector_store_strategy"] == "ChromaDBStrategy":
                vector_store_strategy = ChromaDBStrategy()

            # --- Load Vector Store ---
            vector_store = vector_store_strategy.load_vector_store(
                embedding_strategy.get_embeddings(),
                kb_info["vector_store_path"],
            )
            retriever = vector_store_strategy.get_retriever(vector_store)

            # --- Language Model Strategy ---
            if llm_option == "Groq":
                llm_strategy = GroqLLMStrategy(api_key=GROQ_API_KEY)
            else:  # Vertex AI
                llm_strategy = VertexAILLMStrategy()

            llm = llm_strategy.get_llm()

            # --- RAG Chain using LCEL ---
            from langchain_core.output_parsers import StrOutputParser
            from langchain_core.prompts import ChatPromptTemplate
            from langchain_core.runnables import RunnablePassthrough

            template = """
            Answer the question based only on the following context:
            {context}

            Question: {question}
            """
            prompt_template = ChatPromptTemplate.from_template(template)

            def format_docs(docs):
                return "\n\n".join(doc.page_content for doc in docs)

            rag_chain = (
                {"context": retriever | format_docs, "question": RunnablePassthrough()}
                | prompt_template
                | llm
                | StrOutputParser()
            )

            response = rag_chain.invoke(prompt)

            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.markdown(response)
