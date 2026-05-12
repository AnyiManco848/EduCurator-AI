# Nodo LangGraph: detecta contradicciones o información inconsistente entre documentos del curso.

from app.agents.state import AgentState


def detect_conflicts_node(state: AgentState) -> AgentState:
    """Flags contradictory claims or outdated information by comparing retrieved context."""
    pass
