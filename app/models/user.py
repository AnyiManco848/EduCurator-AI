# Modelo SQLAlchemy para usuarios del sistema (profesores y revisores).

from sqlalchemy import Column, String, Boolean, DateTime
from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    name = Column(String)
    role = Column(String, default="professor")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime)
