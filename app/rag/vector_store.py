# Wrapper sobre ChromaDB: inicialización, upsert, búsqueda por vector y eliminación de chunks.

import chromadb


class VectorStore:
    """Manages the ChromaDB collection lifecycle and provides typed CRUD operations."""

    def __init__(self, host: str, port: int, collection_name: str):
        pass

    def upsert(self, chunk_id: str, embedding: list[float], metadata: dict, document: str) -> None:
        pass

    def upsert_batch(self, chunks: list[dict]) -> None:
        pass

    def query(self, embedding: list[float], top_k: int) -> list[dict]:
        pass

    def delete(self, chunk_id: str) -> None:
        pass

    def delete_by_document(self, document_id: str) -> None:
        pass

    def get_by_id(self, chunk_id: str) -> dict | None:
        pass
