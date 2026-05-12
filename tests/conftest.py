# Fixtures compartidas de pytest: BD en memoria, mocks de embedder y factory de documentos de prueba.

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.base import Base


@pytest.fixture(scope="session")
def db_engine():
    """Creates an in-memory SQLite engine for the test session."""
    pass


@pytest.fixture(scope="function")
def db_session(db_engine):
    """Provides a clean database session that rolls back after each test."""
    pass


@pytest.fixture
def sample_document_data() -> dict:
    pass


@pytest.fixture
def mock_embedder():
    pass


@pytest.fixture
def mock_vector_store():
    pass
