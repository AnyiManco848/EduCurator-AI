# Capa de servicio para logging estructurado: registra eventos del sistema y del agente en BD y Langfuse.

from app.observability.tracer import Tracer


class LoggingService:
    """Centralizes structured logging for agent runs, approvals, and system events."""

    def __init__(self, tracer: Tracer):
        pass

    def log_ingestion(self, document_id: str, metadata: dict) -> None:
        pass

    def log_agent_run(self, run_id: str, course_id: str, metadata: dict) -> None:
        pass

    def log_suggestion_created(self, suggestion_id: str, suggestion_type: str, confidence: float) -> None:
        pass

    def log_approval_decision(self, suggestion_id: str, decision: str, reviewer_id: str) -> None:
        pass

    def log_error(self, context: str, error: Exception) -> None:
        pass
