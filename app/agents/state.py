# Define AgentState como TypedDict para el grafo LangGraph: transporta todos los datos entre nodos.

from typing import TypedDict, Any


class AgentState(TypedDict):
    # Documentos a procesar en este ciclo de análisis
    documents: list[dict]
    # ID del documento que el grafo está procesando actualmente
    current_document_id: str
    # Fragmentos de texto generados por el nodo de chunking
    chunks: list[dict]
    # Vectores de embedding generados por el nodo de embed
    embeddings: list[list[float]]
    # Resultados del análisis semántico (redundancias, conflictos, etc.)
    analysis_results: dict[str, Any]
    # Sugerencias propuestas por el agente, pendientes de aprobación humana
    suggestions: list[dict]
    # Errores acumulados durante la ejecución del grafo
    errors: list[str]
    # Metadatos auxiliares: course_id, run_id, timestamps, etc.
    metadata: dict[str, Any]
