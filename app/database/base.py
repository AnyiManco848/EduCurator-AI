# Declarative base de SQLAlchemy compartida por todos los modelos del proyecto.

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
