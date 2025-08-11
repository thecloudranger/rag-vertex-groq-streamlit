from abc import ABC, abstractmethod
from typing import List
from langchain.schema import Document
from langchain.vectorstores import VectorStore


class VectorStoreStrategy(ABC):
    """
    Abstract base class for vector store strategies.
    """

    @abstractmethod
    def create_vector_store(
        self,
        documents: List[Document],
        embeddings,
        persist_directory: str = None,
    ) -> VectorStore:
        """
        Creates a vector store from a list of documents.
        """
        pass

    @abstractmethod
    def load_vector_store(self, embeddings, persist_directory: str) -> VectorStore:
        """
        Loads a vector store from disk.
        """
        pass

    @abstractmethod
    def get_retriever(self, vector_store: VectorStore):
        """
        Returns a retriever for the given vector store.
        """
        pass
