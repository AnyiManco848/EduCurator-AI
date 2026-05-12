# Grafo principal de LangGraph: conecta todos los nodos de análisis en secuencia con edges condicionales.

from langgraph.graph import StateGraph, START, END
from app.agents.state import AgentState
from app.agents.nodes.ingest_node import ingest_node
from app.agents.nodes.chunk_node import chunk_node
from app.agents.nodes.embed_node import embed_node
from app.agents.nodes.analyze_node import analyze_node
from app.agents.nodes.detect_redundancy_node import detect_redundancy_node
from app.agents.nodes.detect_conflicts_node import detect_conflicts_node
from app.agents.nodes.suggest_node import suggest_node
from app.agents.nodes.faq_node import faq_node
from app.agents.nodes.human_approval_node import human_approval_node


def has_errors(state: AgentState) -> str:
    """Conditional edge: routes to END if errors exist, otherwise continues."""
    pass


def build_workflow() -> StateGraph:
    """Constructs and compiles the full LangGraph workflow."""
    pass


def run_workflow(document_ids: list[str], course_id: str) -> AgentState:
    """Executes the compiled workflow for a given list of document IDs."""
    pass
