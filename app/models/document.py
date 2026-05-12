# Modelo SQLAlchemy que representa un documento del curso con su estado y metadatos.

from sqlalchemy import Column, String, Text, DateTime, Enum as SAEnum
from sqlalchemy.dialects.sqlite import JSON
from app.database.base import Base
from app.core.enums import DocumentStatus


class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    filename = Column(String, nullable=False)
    file_type = Column(String, nullable=False)
    content = Column(Text)
    status = Column(SAEnum(DocumentStatus), default=DocumentStatus.ACTIVE, nullable=False)
    course_id = Column(String, nullable=False)
    uploaded_at = Column(DateTime)
    updated_at = Column(DateTime)
    checksum = Column(String)
