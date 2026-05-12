# Nodo LangGraph: genera sugerencias de acción (merge, update, remove, split) con score de confianza.

from app.agents.state import AgentState


def suggest_node(state: AgentState) -> AgentState:
    """Creates structured Suggestion objects from analysis results, never applying them directly."""
    pass
