# API Reference

## Services

### DocumentService

| Method | Parameters | Returns | Description |
|---|---|---|---|
| `upload_document` | `file_path: str, course_id: str` | `dict` | Parse, store and trigger pipeline |
| `get_document` | `document_id: str` | `dict` | Fetch document metadata |
| `list_documents` | `course_id: str \| None` | `list[dict]` | All documents, optionally filtered |
| `update_status` | `document_id: str, status: DocumentStatus` | `dict` | Change document status |
| `archive_document` | `document_id: str` | `dict` | Mark as ARCHIVED |

### SuggestionService

| Method | Parameters | Returns | Description |
|---|---|---|---|
| `list_pending` | — | `list[dict]` | All PENDING suggestions |
| `get_high_confidence` | `threshold: float` | `list[dict]` | Suggestions above threshold |
| `list_by_type` | `suggestion_type: SuggestionType` | `list[dict]` | Filter by type |

### ApprovalService

| Method | Parameters | Returns | Description |
|---|---|---|---|
| `approve` | `suggestion_id, reviewer_id, notes` | `dict` | Apply suggestion to content |
| `reject` | `suggestion_id, reviewer_id, notes` | `dict` | Mark as REJECTED |
| `defer` | `suggestion_id, reviewer_id, notes` | `dict` | Mark as DEFERRED |
| `bulk_approve` | `suggestion_ids, reviewer_id` | `list[dict]` | Approve multiple at once |

## Enums

### DocumentStatus
`ACTIVE` | `NEEDS_REVIEW` | `PENDING_APPROVAL` | `ARCHIVED`

### SuggestionType
`MERGE` | `UPDATE` | `REMOVE` | `FAQ_CREATION` | `SPLIT`

### SuggestionStatus
`PENDING` | `APPROVED` | `REJECTED` | `DEFERRED`

### FeedbackType
`POSITIVE` | `NEGATIVE` | `PARTIAL`
