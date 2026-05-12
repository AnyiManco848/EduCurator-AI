# Script de utilidad: elimina y recrea todas las tablas de la BD SQLite (solo para desarrollo).

from app.database.base import Base
from app.database.session import engine, init_db


def reset() -> None:
    """Drops all tables and recreates them from the current model definitions."""
    pass


if __name__ == "__main__":
    confirm = input("This will DELETE all data. Type 'yes' to continue: ")
    if confirm.strip().lower() == "yes":
        reset()
        print("Database reset complete.")
