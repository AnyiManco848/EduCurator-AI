# Capa de servicio para aprobaciones: aplica o rechaza sugerencias tras confirmación humana.

from app.database.repositories.suggestion_repository import SuggestionRepository
from app.core.enums import SuggestionStatus


class ApprovalService:
    """Applies approved suggestions to official content only after explicit human sign-off."""

    def __init__(self, suggestion_repo: SuggestionRepository):
        pass

    def approve(self, suggestion_id: str, reviewer_id: str, notes: str = "") -> dict:
        """Marks suggestion as APPROVED and executes the proposed content change."""
        pass

    def reject(self, suggestion_id: str, reviewer_id: str, notes: str = "") -> dict:
        pass

    def defer(self, suggestion_id: str, reviewer_id: str, notes: str = "") -> dict:
        pass

    def bulk_approve(self, suggestion_ids: list[str], reviewer_id: str) -> list[dict]:
        pass
