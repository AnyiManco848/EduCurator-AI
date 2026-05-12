# Setup Guide

## Local Development

### Requirements

- Python 3.11+
- `pip` or `uv`
- Docker (optional, for ChromaDB and Langfuse)

### Step-by-Step

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements-dev.txt

# 3. Copy and configure .env
cp .env.example .env
# Set OPENAI_API_KEY and LANGFUSE_* keys

# 4. Start external services with Docker
docker compose -f docker-compose.dev.yml up chromadb -d

# 5. Initialize database
python -c "from app.database.session import init_db; init_db()"

# 6. (Optional) Load sample data
python scripts/seed_data.py

# 7. Run Streamlit
streamlit run app/ui/dashboard.py
```

## Running Only ChromaDB (without full Docker)

```bash
docker run -p 8000:8000 chromadb/chroma:latest
```

## Testing

```bash
pytest                        # full suite with coverage
pytest -k test_chunking       # specific test
pytest --no-cov               # skip coverage for speed
```

## Resetting the Database

```bash
python scripts/reset_db.py
```
