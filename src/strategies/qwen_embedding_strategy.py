from typing import List, Dict, Any
from google.cloud import aiplatform
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value
from langchain.schema.embeddings import Embeddings
from .embedding_strategy import EmbeddingStrategy
import vertexai


class QwenEmbeddingStrategy(EmbeddingStrategy, Embeddings):
    """
    Embedding strategy for a custom Qwen model on Vertex AI.
    """

    def __init__(
        self,
        project_id: str,
        endpoint_id: str,
        location: str,
        endpoint_domain: str,
    ):
        self.project_id = project_id
        self.endpoint_id = endpoint_id
        self.location = location
        self.endpoint_domain = endpoint_domain
        print(
            f"endpoint_domain={endpoint_domain}, project_id={project_id}, location={location}"
        )
        aiplatform.init(project=project_id, location=location)
        client_options = {
            "api_endpoint": f"{self.location}-aiplatform.googleapis.com"
        }  # regional endpoint
        self.client = aiplatform.gapic.PredictionServiceClient(
            client_options=client_options
        )
        vertexai.init(project=project_id, location=location)

    def _predict(self, instances: List[Dict[str, Any]]) -> List[List[float]]:
        """
        Calls the Vertex AI endpoint for predictions.
        """
        # The format of each instance should conform to the deployed model's prediction input schema.
        instances = [
            json_format.ParseDict(instance_dict, Value()) for instance_dict in instances
        ]
        endpoint_url = f"https://{self.endpoint_domain}/v1/projects/{self.project_id}/locations/{self.location}/endpoints/{self.endpoint_id}:predict"
        print(f"Calling endpoint: {endpoint_url}")
        parameters_dict = {}
        parameters = json_format.ParseDict(parameters_dict, Value())
        response = self.client.predict(
            endpoint=endpoint_url, instances=instances, parameters=parameters
        )
        print("response:", response)

        return [
            json_format.MessageToDict(prediction)["embedding"]
            for prediction in response.predictions
        ]

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Embeds a list of documents.
        """
        instances = [{"inputs": text} for text in texts]
        return self._predict(instances)

    def embed_query(self, text: str) -> List[float]:
        """
        Embeds a single query.
        """
        instances = [{"inputs": text}]
        return self._predict(instances)[0]

    def get_embeddings(self) -> Embeddings:
        """
        Returns self, as this class implements the Embeddings interface.
        """
        return self
