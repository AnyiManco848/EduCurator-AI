# Herramienta LangGraph: abstracción sobre el LLM configurado (OpenAI, Gemini u Ollama).

class LLMTool:
    """Provider-agnostic LLM wrapper; swaps backend via config without changing agent code."""

    def __init__(self, provider: str, model: str):
        pass

    def complete(self, prompt: str, system: str = "") -> str:
        pass

    def complete_with_json(self, prompt: str, system: str = "") -> dict:
        pass
