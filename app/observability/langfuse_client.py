# Wrapper sobre el SDK de Langfuse para tracing de ingestas, análisis, sugerencias y aprobaciones.

from langfuse import Langfuse
from app.core.config import get_settings


class LangfuseClient:
    """Manages the Langfuse connection and exposes typed trace/span helpers."""

    def __init__(self):
        pass

    def trace_ingestion(self, document_id: str, metadata: dict):
        """Creates a Langfuse trace for a document ingestion event."""
        pass

    def trace_agent_run(self, run_id: str, input_data: dict):
        """Opens a root trace for a full agent workflow execution."""
        pass

    def trace_suggestion(self, suggestion_id: str, suggestion_type: str, confidence: float):
        pass

    def trace_approval(self, suggestion_id: str, decision: str, reviewer_id: str):
        pass

    def span(self, trace, name: str, input_data: dict = None):
        """Opens a child span within an existing trace."""
        pass

    def score(self, trace_id: str, name: str, value: float):
        pass

    def flush(self):
        pass
