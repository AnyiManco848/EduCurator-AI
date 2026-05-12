# Parseo de documentos: extrae texto plano de archivos PDF, DOCX y TXT.

import pdfplumber
from docx import Document as DocxDocument
from app.core.exceptions import UnsupportedFileTypeError


def parse_document(file_path: str) -> str:
    """Dispatches to the correct parser based on file extension and returns raw text."""
    pass


def parse_pdf(file_path: str) -> str:
    pass


def parse_docx(file_path: str) -> str:
    pass


def parse_txt(file_path: str) -> str:
    pass


def compute_checksum(file_path: str) -> str:
    """Returns SHA-256 hex digest of the file for deduplication."""
    pass
