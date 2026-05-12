# Agent Flow

## Node Descriptions

| Node | Input | Output | Purpose |
|---|---|---|---|
| `ingest_node` | document IDs | raw text per doc | Parse PDF/DOCX/TXT |
| `chunk_node` | raw text | list of chunks | Split text with overlap |
| `embed_node` | chunks | embeddings | Compute and store vectors |
| `analyze_node` | chunks + retrieval | analysis_results | Semantic overview |
| `detect_redundancy_node` | analysis_results | redundancy flags | Cross-doc overlap detection |
| `detect_conflicts_node` | analysis_results | conflict flags | Factual contradiction detection |
| `suggest_node` | all flags | suggestions list | Generate typed suggestions |
| `faq_node` | document content | FAQ suggestions | Detect question patterns |
| `human_approval_node` | suggestions | persisted state | ✋ Pause for human review |

## State Shape

```python
AgentState = {
    "documents": [...],           # input docs
    "current_document_id": "...", # cursor
    "chunks": [...],              # after chunk_node
    "embeddings": [[...]],        # after embed_node
    "analysis_results": {...},    # after analyze_node
    "suggestions": [...],         # after suggest/faq nodes
    "errors": [...],              # accumulated errors
    "metadata": {...},            # run_id, course_id, timestamps
}
```

## Error Handling

Any unhandled exception within a node should:
1. Append a descriptive string to `state["errors"]`
2. Return the state — never raise directly
3. The conditional edge `has_errors()` will route to END
