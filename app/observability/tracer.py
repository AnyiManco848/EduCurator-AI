# Facade de observabilidad: unifica logging estándar y trazado Langfuse en una interfaz simple.

import logging
from app.observability.langfuse_client import LangfuseClient


class Tracer:
    """Single entry point for all observability: wraps Python logging + Langfuse tracing."""

    def __init__(self, langfuse_client: LangfuseClient):
        pass

    def info(self, message: str, context: dict = None) -> None:
        pass

    def warning(self, message: str, context: dict = None) -> None:
        pass

    def error(self, message: str, error: Exception = None, context: dict = None) -> None:
        pass

    def start_trace(self, name: str, input_data: dict = None):
        pass

    def end_trace(self, trace, output_data: dict = None) -> None:
        pass
