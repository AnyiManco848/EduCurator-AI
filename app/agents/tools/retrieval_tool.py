# Herramienta LangGraph: envuelve el Retriever RAG como tool invocable por el agente.

from app.rag.retriever import Retriever


class RetrievalTool:
    """Wraps the RAG Retriever as a LangGraph-compatible callable tool."""

    def __init__(self, retriever: Retriever):
        pass

    def __call__(self, query: str, top_k: int = 5) -> list[dict]:
        pass
