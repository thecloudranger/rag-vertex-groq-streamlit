from abc import ABC, abstractmethod
from langchain_core.language_models.llms import LLM


class LanguageModelStrategy(ABC):
    """
    Abstract base class for language model strategies.
    """

    @abstractmethod
    def get_llm(self) -> LLM:
        """
        Returns a LangChain-compatible LLM object.
        """
        pass
