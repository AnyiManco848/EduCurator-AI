# Centraliza todos los prompts del sistema como constantes; los nodos los importan desde aquí.

REDUNDANCY_DETECTION_PROMPT = """
You are an expert academic content curator. Given the following document chunk and a set of
retrieved similar chunks from the knowledge base, identify any redundant content.

Document chunk:
{chunk}

Similar chunks:
{similar_chunks}

Analyze whether these chunks contain substantially overlapping information. Return a JSON object with:
- is_redundant: boolean
- confidence: float between 0 and 1
- reasoning: string explaining your decision
- affected_document_ids: list of document IDs involved
"""

CONFLICT_DETECTION_PROMPT = """
You are an expert academic content curator. Given the following document chunk and related
retrieved context, identify any factual contradictions or inconsistencies.

Document chunk:
{chunk}

Related context:
{context}

Identify any conflicting statements. Return a JSON object with:
- has_conflict: boolean
- confidence: float between 0 and 1
- reasoning: string explaining the conflict
- conflicting_statements: list of conflicting text pairs
"""

FAQ_GENERATION_PROMPT = """
You are an expert academic content curator. Analyze the following course document content and
identify the most common questions students might have.

Document content:
{content}

Generate a FAQ section. Return a JSON object with:
- faqs: list of objects with 'question' and 'answer' fields
- confidence: float between 0 and 1
- source_document_id: string
"""

SUGGESTION_GENERATION_PROMPT = """
You are an expert academic content curator. Based on the following analysis results, generate
actionable suggestions to improve the course knowledge base.

Analysis results:
{analysis_results}

For each issue found, propose one of: MERGE, UPDATE, REMOVE, FAQ_CREATION, SPLIT.
Return a JSON array where each item has:
- type: one of the suggestion types above
- description: clear human-readable description
- reasoning: why this change is needed
- confidence: float between 0 and 1
- proposed_content: the suggested new content (if applicable)
- affected_document_ids: list of document IDs
"""

CONFIDENCE_SCORING_PROMPT = """
You are evaluating the confidence level for the following suggestion about academic content.

Suggestion:
{suggestion}

Supporting evidence:
{evidence}

Rate the confidence from 0.0 to 1.0 where:
- 0.8-1.0: high confidence, clear evidence
- 0.5-0.79: medium confidence, some ambiguity
- 0.0-0.49: low confidence, needs human review

Return a JSON object with:
- confidence: float
- rationale: brief explanation
"""
