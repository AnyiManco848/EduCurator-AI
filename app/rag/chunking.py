# Estrategias de chunking de texto: tamaño fijo con overlap y chunking semántico por párrafos.

from app.core.constants import DEFAULT_CHUNK_SIZE, DEFAULT_CHUNK_OVERLAP


class TextChunker:
    """Splits raw text into overlapping chunks suitable for embedding and retrieval."""

    def __init__(self, chunk_size: int = DEFAULT_CHUNK_SIZE, overlap: int = DEFAULT_CHUNK_OVERLAP):
        pass

    def chunk(self, text: str, document_id: str) -> list[dict]:
        """Returns list of dicts with keys: chunk_id, document_id, text, index."""
        pass

    def chunk_by_paragraph(self, text: str, document_id: str) -> list[dict]:
        pass
