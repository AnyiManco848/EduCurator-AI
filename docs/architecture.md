# Architecture

## Layers

| Layer | Responsibility | Key modules |
|---|---|---|
| UI | Professor-facing Streamlit interface | `app/ui/` |
| Services | Orchestration and business rules | `app/services/` |
| Agents | LangGraph agentic pipeline | `app/agents/` |
| RAG | Chunking, embedding, retrieval | `app/rag/` |
| Database | SQLite persistence via SQLAlchemy | `app/database/` |
| Observability | Tracing via Langfuse | `app/observability/` |

## Dependency Rules

- UI calls Services only — never Agents or RAG directly.
- Services may call Agents and Repositories.
- Agents call RAG tools and write to Repositories via Services.
- The `human_approval_node` is the only point where agent output can become official content, and only after professor approval.

## LangGraph Workflow

```
START
  └─► ingest_node
        └─► chunk_node
              └─► embed_node
                    └─► analyze_node
                          └─► detect_redundancy_node
                                └─► detect_conflicts_node
                                      └─► suggest_node
                                            └─► faq_node
                                                  └─► human_approval_node ✋
                                                        └─► END
```

Conditional edges from any node route to END when `state.errors` is non-empty.

## Data Flow for Document Upload

1. Professor uploads file via `1_upload.py`
2. `DocumentService.upload_document()` parses file, stores metadata in SQLite
3. Triggers `run_workflow()` with the new document ID
4. Agent processes through all nodes, stores embeddings in ChromaDB
5. `human_approval_node` persists suggestions to SQLite with status `PENDING`
6. Professor reviews in `3_approve.py`
7. `ApprovalService.approve()` applies the change (or rejects/defers)
