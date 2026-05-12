# Herramienta LangGraph: calcula similitud semántica entre dos textos o chunks del knowledge base.

class SimilarityTool:
    """Computes cosine similarity between text snippets using the configured embedder."""

    def __call__(self, text_a: str, text_b: str) -> float:
        pass

    def find_similar_chunks(self, chunk_id: str, threshold: float) -> list[dict]:
        pass
