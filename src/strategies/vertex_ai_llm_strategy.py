from langchain_google_vertexai import VertexAI
from .language_model_strategy import LanguageModelStrategy


class VertexAILLMStrategy(LanguageModelStrategy):
    """
    Language model strategy for Vertex AI.
    """

    def __init__(self, model_name: str = "gemini-pro"):
        self.model_name = model_name

    def get_llm(self) -> VertexAI:
        """
        Returns a VertexAI LLM object.
        """
        return VertexAI(model_name=self.model_name)
