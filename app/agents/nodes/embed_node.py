# Nodo LangGraph: genera embeddings para cada chunk y los persiste en ChromaDB.

from app.agents.state import AgentState


def embed_node(state: AgentState) -> AgentState:
    """Computes vector embeddings for all chunks and upserts them into the vector store."""
    pass
