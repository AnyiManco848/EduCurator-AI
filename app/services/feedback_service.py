# Capa de servicio para feedback del profesor: registra opiniones que el agente usa para mejorar.

from app.database.repositories.feedback_repository import FeedbackRepository
from app.core.enums import FeedbackType


class FeedbackService:
    """Records professor feedback on suggestions to enable agent learning over time."""

    def __init__(self, repository: FeedbackRepository):
        pass

    def submit_feedback(self, suggestion_id: str, feedback_type: FeedbackType, comment: str = "") -> dict:
        pass

    def list_by_suggestion(self, suggestion_id: str) -> list[dict]:
        pass

    def get_feedback_summary(self) -> dict:
        """Returns aggregated counts by feedback type for analytics purposes."""
        pass
