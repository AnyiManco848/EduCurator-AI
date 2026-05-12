# Abstracción de embeddings: BaseEmbedder + implementaciones para SentenceTransformers y OpenAI.

from abc import ABC, abstractmethod


class BaseEmbedder(ABC):
    """Abstract interface for all embedding providers."""

    @abstractmethod
    def embed(self, text: str) -> list[float]:
        pass

    @abstractmethod
    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        pass


class SentenceTransformerEmbedder(BaseEmbedder):
    """Generates embeddings using a local sentence-transformers model."""

    def __init__(self, model_name: str):
        pass

    def embed(self, text: str) -> list[float]:
        pass

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        pass


class OpenAIEmbedder(BaseEmbedder):
    """Generates embeddings via the OpenAI Embeddings API."""

    def __init__(self, model: str, api_key: str):
        pass

    def embed(self, text: str) -> list[float]:
        pass

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        pass


def get_embedder(provider: str) -> BaseEmbedder:
    """Factory: returns the configured embedder based on the provider setting."""
    pass
