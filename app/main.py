# Punto de entrada de la aplicación: inicializa la BD, verifica configuración y arranca Streamlit.

from app.database.session import init_db
from app.core.config import get_settings


def startup() -> None:
    """Runs all initialization tasks before the Streamlit app accepts traffic."""
    pass


def main() -> None:
    startup()


if __name__ == "__main__":
    main()
