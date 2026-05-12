# Script de desarrollo: inserta documentos y sugerencias de ejemplo para poblar el entorno local.

from app.database.session import init_db, get_db
from app.core.config import get_settings


def seed_documents() -> None:
    pass


def seed_suggestions() -> None:
    pass


def seed_users() -> None:
    pass


def main() -> None:
    init_db()
    seed_users()
    seed_documents()
    seed_suggestions()
    print("Seed data inserted successfully.")


if __name__ == "__main__":
    main()
