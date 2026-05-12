# Validadores de entrada: archivos subidos, IDs de documentos y parámetros de configuración.

from app.core.constants import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB
from app.core.exceptions import UnsupportedFileTypeError, FileTooLargeError


def validate_file_extension(filename: str) -> bool:
    pass


def validate_file_size(file_path: str) -> bool:
    pass


def validate_document_id(document_id: str) -> bool:
    pass


def validate_confidence_score(score: float) -> bool:
    pass


def validate_course_id(course_id: str) -> bool:
    pass
