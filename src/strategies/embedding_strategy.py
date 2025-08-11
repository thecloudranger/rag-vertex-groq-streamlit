from abc import ABC, abstractmethod
from typing import List
from langchain.schema.embeddings import Embeddings


class EmbeddingStrategy(ABC):
    """
    Abstract base class for embedding strategies.
    """

    @abstractmethod
    def get_embeddings(self) -> Embeddings:
        """
        Returns a LangChain-compatible embedding object.
        """
        pass

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Embeds a list of documents.
        """
        return self.get_embeddings().embed_documents(texts)

    def embed_query(self, text: str) -> List[float]:
        """
        Embeds a single query.
        """
        return self.get_embeddings().embed_query(text)
