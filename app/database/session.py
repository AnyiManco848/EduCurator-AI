# Gestión del ciclo de vida de la sesión SQLAlchemy: engine, SessionLocal y dependencia get_db.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.core.config import get_settings

settings = get_settings()

engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """Yields a database session and ensures it is closed after use."""
    pass


def init_db():
    """Creates all tables defined in the models if they don't exist."""
    pass
