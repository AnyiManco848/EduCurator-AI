# Repositorio de acceso a datos para la entidad Document: operaciones CRUD y consultas de dominio.

from sqlalchemy.orm import Session
from app.models.document import Document
from app.core.enums import DocumentStatus


class DocumentRepository:
    def __init__(self, db: Session):
        pass

    def create(self, document: Document) -> Document:
        pass

    def get_by_id(self, document_id: str) -> Document | None:
        pass

    def update(self, document: Document) -> Document:
        pass

    def delete(self, document_id: str) -> bool:
        pass

    def list_all(self) -> list[Document]:
        pass

    def list_by_status(self, status: DocumentStatus) -> list[Document]:
        pass

    def get_by_checksum(self, checksum: str) -> Document | None:
        pass

    def list_by_course(self, course_id: str) -> list[Document]:
        pass
