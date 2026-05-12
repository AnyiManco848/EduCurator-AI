# Repositorio de acceso a datos para la entidad Feedback: CRUD y consulta por sugerencia.

from sqlalchemy.orm import Session
from app.models.feedback import Feedback


class FeedbackRepository:
    def __init__(self, db: Session):
        pass

    def create(self, feedback: Feedback) -> Feedback:
        pass

    def get_by_id(self, feedback_id: str) -> Feedback | None:
        pass

    def update(self, feedback: Feedback) -> Feedback:
        pass

    def delete(self, feedback_id: str) -> bool:
        pass

    def list_all(self) -> list[Feedback]:
        pass

    def list_by_suggestion(self, suggestion_id: str) -> list[Feedback]:
        pass
