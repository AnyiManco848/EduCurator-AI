# Repositorio de acceso a datos para la entidad Suggestion: CRUD y filtros por estado/tipo.

from sqlalchemy.orm import Session
from app.models.suggestion import Suggestion
from app.core.enums import SuggestionStatus, SuggestionType


class SuggestionRepository:
    def __init__(self, db: Session):
        pass

    def create(self, suggestion: Suggestion) -> Suggestion:
        pass

    def get_by_id(self, suggestion_id: str) -> Suggestion | None:
        pass

    def update(self, suggestion: Suggestion) -> Suggestion:
        pass

    def delete(self, suggestion_id: str) -> bool:
        pass

    def list_all(self) -> list[Suggestion]:
        pass

    def list_by_status(self, status: SuggestionStatus) -> list[Suggestion]:
        pass

    def list_by_type(self, suggestion_type: SuggestionType) -> list[Suggestion]:
        pass

    def list_pending(self) -> list[Suggestion]:
        pass
