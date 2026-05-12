# Enumeraciones del dominio: estados de documentos, tipos de sugerencia, estados de revisión y feedback.

from enum import Enum


class DocumentStatus(str, Enum):
    ACTIVE = "active"
    NEEDS_REVIEW = "needs_review"
    PENDING_APPROVAL = "pending_approval"
    ARCHIVED = "archived"


class SuggestionType(str, Enum):
    MERGE = "merge"
    UPDATE = "update"
    REMOVE = "remove"
    FAQ_CREATION = "faq_creation"
    SPLIT = "split"


class SuggestionStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    DEFERRED = "deferred"


class FeedbackType(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    PARTIAL = "partial"
