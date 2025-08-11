from langchain_community.embeddings import HuggingFaceEmbeddings
from .embedding_strategy import EmbeddingStrategy


class HuggingFaceEmbeddingStrategy(EmbeddingStrategy):
    """
    Embedding strategy for Hugging Face Sentence Transformers.
    """

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model_name = model_name

    def get_embeddings(self) -> HuggingFaceEmbeddings:
        """
        Returns a HuggingFaceEmbeddings object.
        """
        return HuggingFaceEmbeddings(model_name=self.model_name)
