# Clase Retriever: consulta ChromaDB para recuperar chunks relevantes por similitud semántica.

from app.rag.vector_store import VectorStore
from app.rag.embeddings import BaseEmbedder


class Retriever:
    """Performs semantic search over the vector store to support RAG queries."""

    def __init__(self, vector_store: VectorStore, embedder: BaseEmbedder):
        pass

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Returns top_k most semantically similar chunks for the given query."""
        pass

    def search_similar_chunks(self, chunk_id: str, threshold: float = 0.85) -> list[dict]:
        """Returns all chunks whose similarity to chunk_id exceeds the given threshold."""
        pass

    def get_document_chunks(self, document_id: str) -> list[dict]:
        """Returns all stored chunks belonging to the specified document."""
        pass
