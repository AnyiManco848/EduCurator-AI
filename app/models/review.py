# Modelo SQLAlchemy que registra cada revisión humana realizada sobre una sugerencia.

from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from app.database.base import Base


class Review(Base):
    __tablename__ = "reviews"

    id = Column(String, primary_key=True)
    suggestion_id = Column(String, ForeignKey("suggestions.id"), nullable=False)
    reviewer_id = Column(String, nullable=False)
    decision = Column(String, nullable=False)
    notes = Column(Text)
    reviewed_at = Column(DateTime)
