# Jerarquía de excepciones personalizadas para el dominio EduCurator AI.


class EduCuratorError(Exception):
    """Base exception for all application errors."""
    pass


class DocumentNotFoundError(EduCuratorError):
    pass


class UnsupportedFileTypeError(EduCuratorError):
    pass


class FileTooLargeError(EduCuratorError):
    pass


class EmbeddingError(EduCuratorError):
    pass


class VectorStoreError(EduCuratorError):
    pass


class SuggestionNotFoundError(EduCuratorError):
    pass


class ApprovalRequiredError(EduCuratorError):
    """Raised when an action requires human approval before proceeding."""
    pass


class AgentWorkflowError(EduCuratorError):
    pass


class LLMProviderError(EduCuratorError):
    pass
