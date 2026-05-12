# Capa de servicio para sugerencias: consulta, filtrado y preparación para revisión humana.

from app.database.repositories.suggestion_repository import SuggestionRepository
from app.core.enums import SuggestionStatus, SuggestionType


class SuggestionService:
    """Provides read access to suggestions and supports filtering for the review dashboard."""

    def __init__(self, repository: SuggestionRepository):
        pass

    def get_suggestion(self, suggestion_id: str) -> dict:
        pass

    def list_pending(self) -> list[dict]:
        pass

    def list_by_document(self, document_id: str) -> list[dict]:
        pass

    def list_by_type(self, suggestion_type: SuggestionType) -> list[dict]:
        pass

    def get_high_confidence(self, threshold: float = 0.8) -> list[dict]:
        pass
