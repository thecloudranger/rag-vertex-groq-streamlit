import os
import json
from typing import List, Dict
from .knowledge_base import KnowledgeBase
from ..strategies.embedding_strategy import EmbeddingStrategy
from ..strategies.vector_store_strategy import VectorStoreStrategy


class KnowledgeBaseManager:
    """
    Manages the creation, loading, and persistence of knowledge bases.
    """

    def __init__(self, logger, metadata_file: str = "knowledge_bases.json"):
        self.logger = logger
        self.metadata_file = metadata_file
        self.knowledge_bases = self._load_metadata()

    def _load_metadata(self) -> Dict[str, Dict]:
        """
        Loads the knowledge base metadata from the metadata file.
        """
        if os.path.exists(self.metadata_file):
            with open(self.metadata_file, "r") as f:
                return json.load(f)
        return {}

    def _save_metadata(self):
        """
        Saves the knowledge base metadata to the metadata file.
        """
        with open(self.metadata_file, "w") as f:
            json.dump(self.knowledge_bases, f, indent=4)

    def create_knowledge_base(
        self,
        name: str,
        file_paths: List[str],
        embedding_strategy: EmbeddingStrategy,
        vector_store_strategy: VectorStoreStrategy,
        vector_store_dir: str = "vector_stores",
    ):
        """
        Creates a new knowledge base.
        """
        if name in self.knowledge_bases:
            raise ValueError(f"Knowledge base '{name}' already exists.")

        self.logger.info(f"Creating knowledge base '{name}'...")

        # Create the knowledge base (load and chunk documents)
        knowledge_base = KnowledgeBase(file_paths, self.logger)

        # Create the vector store (embed and store chunks)
        persist_directory = os.path.join(vector_store_dir, name)
        vector_store = vector_store_strategy.create_vector_store(
            knowledge_base.get_chunks(),
            embedding_strategy.get_embeddings(),
            persist_directory=persist_directory,
        )

        # Save the metadata
        self.knowledge_bases[name] = {
            "file_paths": file_paths,
            "vector_store_path": persist_directory,
            "embedding_strategy": embedding_strategy.__class__.__name__,
            "vector_store_strategy": vector_store_strategy.__class__.__name__,
        }
        self._save_metadata()

        self.logger.info(f"Knowledge base '{name}' created successfully.")
        return knowledge_base

    def get_knowledge_base(self, name: str) -> Dict:
        """
        Returns the metadata for a knowledge base.
        """
        return self.knowledge_bases.get(name)

    def list_knowledge_bases(self) -> List[str]:
        """
        Returns a list of available knowledge bases.
        """
        return list(self.knowledge_bases.keys())
