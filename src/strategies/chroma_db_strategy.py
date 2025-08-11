from typing import List
from langchain.schema import Document
from langchain_community.vectorstores import Chroma
from .vector_store_strategy import VectorStoreStrategy


class ChromaDBStrategy(VectorStoreStrategy):
    """
    Vector store strategy for ChromaDB.
    """

    def create_vector_store(
        self,
        documents: List[Document],
        embeddings,
        persist_directory: str = None,
    ) -> Chroma:
        """
        Creates a ChromaDB vector store from a list of documents.
        """
        return Chroma.from_documents(
            documents, embeddings, persist_directory=persist_directory
        )

    def load_vector_store(self, embeddings, persist_directory: str) -> Chroma:
        """
        Loads a ChromaDB vector store from disk.
        """
        return Chroma(
            persist_directory=persist_directory, embedding_function=embeddings
        )

    def get_retriever(self, vector_store: Chroma):
        """
        Returns a retriever for the given ChromaDB vector store.
        """
        return vector_store.as_retriever()
