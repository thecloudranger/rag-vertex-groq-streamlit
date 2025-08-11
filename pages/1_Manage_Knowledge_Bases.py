import streamlit as st
import logging
import os
from src.utils.logger import get_logger
from src.core.knowledge_base_manager import KnowledgeBaseManager
from src.strategies.vertex_ai_embedding_strategy import VertexAIEmbeddingStrategy
from src.strategies.hugging_face_embedding_strategy import HuggingFaceEmbeddingStrategy
from src.strategies.qwen_embedding_strategy import QwenEmbeddingStrategy
from src.strategies.chroma_db_strategy import ChromaDBStrategy
from src.config import (
    QWEN_PROJECT_ID,
    QWEN_ENDPOINT_ID,
    QWEN_LOCATION,
    QWEN_ENDPOINT_DOMAIN,
)

# --- Logger ---
log_level = st.sidebar.selectbox("Log Level", ("INFO", "DEBUG"), key="log_level_manage")
log_level = logging.DEBUG if log_level == "DEBUG" else logging.INFO
logger = get_logger(__name__, level=log_level)

# --- Knowledge Base Manager ---
kb_manager = KnowledgeBaseManager(logger)

st.title("Manage Knowledge Bases")

# --- Knowledge Base Creation ---
st.header("Create New Knowledge Base")

import uuid

if "form_id" not in st.session_state:
    st.session_state.form_id = str(uuid.uuid4())

with st.form(key=st.session_state.form_id):
    new_kb_name = st.text_input("New Knowledge Base Name")
    uploaded_files = st.file_uploader(
        "Upload Files",
        accept_multiple_files=True,
        type=["pdf", "docx", "txt", "md"],
    )
    embedding_option_create = st.selectbox(
        "Choose Embedding Model",
        ("Vertex AI", "Hugging Face (local)", "Qwen (Vertex AI)"),
        key="embedding_option_create",
    )
    vector_store_option_create = st.selectbox(
        "Choose Vector Store",
        ("ChromaDB",),
        key="vector_store_option_create",
    )
    submitted = st.form_submit_button("Create Knowledge Base")

    if submitted:
        if new_kb_name and uploaded_files:
            with st.spinner(f"Creating Knowledge Base '{new_kb_name}'..."):
                # --- Embedding Strategy ---
                if embedding_option_create == "Vertex AI":
                    embedding_strategy = VertexAIEmbeddingStrategy()
                elif embedding_option_create == "Hugging Face (local)":
                    embedding_strategy = HuggingFaceEmbeddingStrategy()
                else:  # Qwen
                    embedding_strategy = QwenEmbeddingStrategy(
                        project_id=QWEN_PROJECT_ID,
                        endpoint_id=QWEN_ENDPOINT_ID,
                        location=QWEN_LOCATION,
                        endpoint_domain=QWEN_ENDPOINT_DOMAIN,
                    )

                # --- Vector Store Strategy ---
                if vector_store_option_create == "ChromaDB":
                    vector_store_strategy = ChromaDBStrategy()

                # Save uploaded files
                data_dir = "data"
                if not os.path.exists(data_dir):
                    os.makedirs(data_dir)
                file_paths = []
                for uploaded_file in uploaded_files:
                    file_path = os.path.join(data_dir, uploaded_file.name)
                    with open(file_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    file_paths.append(file_path)

                try:
                    kb_manager.create_knowledge_base(
                        new_kb_name,
                        file_paths,
                        embedding_strategy,
                        vector_store_strategy,
                    )
                    st.success(f"Knowledge Base '{new_kb_name}' created!")
                    st.session_state.form_id = str(uuid.uuid4())
                    st.rerun()
                except ValueError as e:
                    st.error(e)
        else:
            st.warning("Please provide a name and upload files.")

# --- List Knowledge Bases ---
st.header("Available Knowledge Bases")
available_kbs = kb_manager.list_knowledge_bases()
if available_kbs:
    for kb_name in available_kbs:
        st.write(f"- {kb_name}")
else:
    st.info("No knowledge bases available.")
