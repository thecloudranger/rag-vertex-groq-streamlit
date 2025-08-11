import os
from dotenv import load_dotenv

load_dotenv()

# Configuration for the RAG application

# Qwen Embedding Model on Vertex AI
QWEN_PROJECT_ID = os.getenv("QWEN_PROJECT_ID")
QWEN_ENDPOINT_ID = os.getenv("QWEN_ENDPOINT_ID")
QWEN_LOCATION = os.getenv("QWEN_LOCATION")
QWEN_ENDPOINT_DOMAIN = os.getenv("QWEN_ENDPOINT_DOMAIN")

# Groq API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
