# Modelo SQLAlchemy para feedback del profesor: permite que el agente aprenda patrones de aprobación.

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Enum as SAEnum
from app.database.base import Base
from app.core.enums import FeedbackType


class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(String, primary_key=True)
    suggestion_id = Column(String, ForeignKey("suggestions.id"), nullable=False)
    type = Column(SAEnum(FeedbackType), nullable=False)
    comment = Column(Text)
    created_at = Column(DateTime)
