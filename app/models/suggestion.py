# Modelo SQLAlchemy para sugerencias del agente: tipo, razonamiento, confianza y estado de aprobación.

from sqlalchemy import Column, String, Float, Text, DateTime, Enum as SAEnum
from sqlalchemy.dialects.sqlite import JSON
from app.database.base import Base
from app.core.enums import SuggestionType, SuggestionStatus


class Suggestion(Base):
    __tablename__ = "suggestions"

    id = Column(String, primary_key=True)
    type = Column(SAEnum(SuggestionType), nullable=False)
    description = Column(Text, nullable=False)
    reasoning = Column(Text)
    confidence_score = Column(Float, nullable=False, default=0.0)
    status = Column(SAEnum(SuggestionStatus), default=SuggestionStatus.PENDING, nullable=False)
    document_ids = Column(JSON)
    proposed_content = Column(Text)
    created_at = Column(DateTime)
    reviewed_at = Column(DateTime)
    reviewer_notes = Column(Text)
