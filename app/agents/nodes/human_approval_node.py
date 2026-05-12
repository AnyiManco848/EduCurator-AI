# Nodo LangGraph: punto de interrupción humana; persiste sugerencias y suspende el grafo para revisión.
# NUNCA aplica cambios al contenido oficial sin aprobación explícita del profesor.

from app.agents.state import AgentState


def human_approval_node(state: AgentState) -> AgentState:
    """
    Persists all pending suggestions to the database and marks the workflow as awaiting review.
    This node is always the final step before any content modification can occur.
    """
    pass
