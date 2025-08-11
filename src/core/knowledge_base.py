from typing import List
from langchain.schema import Document
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


class KnowledgeBase:
    """
    Represents a knowledge base created from a list of files.
    """

    def __init__(self, file_paths: List[str], logger):
        self.file_paths = file_paths
        self.logger = logger
        self.documents = self._load_documents()
        self.chunks = self._split_documents()

    def _load_documents(self) -> List[Document]:
        """
        Loads documents from the specified file paths.
        """
        documents = []
        for file_path in self.file_paths:
            self.logger.info(f"Loading document: {file_path}")
            if file_path.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
            elif file_path.endswith(".docx"):
                loader = Docx2txtLoader(file_path)
            elif file_path.endswith(".txt") or file_path.endswith(".md"):
                loader = TextLoader(file_path)
            else:
                self.logger.error(f"Unsupported file type: {file_path}")
                raise ValueError(f"Unsupported file type: {file_path}")
            documents.extend(loader.load())
        self.logger.info(f"Loaded {len(documents)} documents.")
        return documents

    def _split_documents(self) -> List[Document]:
        """
        Splits the loaded documents into smaller chunks.
        """
        self.logger.info("Splitting documents into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, chunk_overlap=200
        )
        chunks = text_splitter.split_documents(self.documents)
        self.logger.info(f"Created {len(chunks)} chunks.")
        return chunks

    def get_chunks(self) -> List[Document]:
        """
        Returns the document chunks.
        """
        return self.chunks
