from langchain_groq import ChatGroq
from .language_model_strategy import LanguageModelStrategy


class GroqLLMStrategy(LanguageModelStrategy):
    """
    Language model strategy for Groq.
    """

    def __init__(self, model_name: str = "llama3-8b-8192", api_key: str = None):
        self.model_name = model_name
        self.api_key = api_key

    def get_llm(self) -> ChatGroq:
        """
        Returns a ChatGroq LLM object.
        """
        return ChatGroq(model_name=self.model_name, groq_api_key=self.api_key)
