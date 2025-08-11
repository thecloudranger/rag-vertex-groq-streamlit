from langchain_google_vertexai import VertexAIEmbeddings
from .embedding_strategy import EmbeddingStrategy


class VertexAIEmbeddingStrategy(EmbeddingStrategy):
    """
    Embedding strategy for Vertex AI.
    """

    def __init__(self, model_name: str = "text-embedding-005"):
        self.model_name = model_name

    def get_embeddings(self) -> VertexAIEmbeddings:
        """
        Returns a VertexAIEmbeddings object.
        """
        return VertexAIEmbeddings(model_name=self.model_name)
