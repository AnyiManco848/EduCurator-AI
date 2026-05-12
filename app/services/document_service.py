# Capa de servicio para documentos: orquesta parseo, persistencia en BD y disparo del pipeline RAG.

from app.database.repositories.document_repository import DocumentRepository
from app.utils.parser import parse_document
from app.core.enums import DocumentStatus


class DocumentService:
    """Coordinates document ingestion, status management, and retrieval for the UI layer."""

    def __init__(self, repository: DocumentRepository):
        pass

    def upload_document(self, file_path: str, course_id: str) -> dict:
        """Parses file, computes checksum, persists metadata, and triggers the agent pipeline."""
        pass

    def get_document(self, document_id: str) -> dict:
        pass

    def list_documents(self, course_id: str | None = None) -> list[dict]:
        pass

    def update_status(self, document_id: str, status: DocumentStatus) -> dict:
        pass

    def archive_document(self, document_id: str) -> dict:
        pass

    def delete_document(self, document_id: str) -> bool:
        pass

    def get_document_content(self, document_id: str) -> str:
        pass
