# Utilidades generales: generación de IDs, formateo de fechas y serialización de datos.

import uuid
from datetime import datetime


def generate_id() -> str:
    """Returns a new UUID4 string for use as primary key."""
    pass


def utcnow() -> datetime:
    pass


def truncate_text(text: str, max_chars: int = 200) -> str:
    pass


def safe_json_loads(text: str) -> dict | list | None:
    """Parses JSON string without raising; returns None on failure."""
    pass


def flatten_list(nested: list[list]) -> list:
    pass
