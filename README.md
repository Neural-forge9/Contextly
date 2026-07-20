# RAG Project

This repository contains the initial building blocks for a Retrieval-Augmented
Generation (RAG) application.

## Completed So Far

### FastAPI App

- Created a minimal FastAPI application in `main.py`.
- Added a health check endpoint:

```http
GET /health
```

Expected response:

```json
{
  "status": "ok"
}
```

### PDF Text Extraction

- Added `extract_text_from_pdf()` in `chunking.py`.
- Uses `pypdf.PdfReader` to read a PDF file.
- Extracts text from all pages and returns it as a single string.

### Text Chunking

- Added `chunk_text()` in `chunking.py`.
- Splits text into overlapping character-based chunks.
- Default settings:
  - `chunk_size=1000`
  - `overlap=100`

### OpenAI Embeddings

- Added `get_embedding()` in `embeddings.py`.
- Uses the OpenAI Python SDK.
- Current embedding model:

```text
text-embedding-3-small
```

### Database Connection Check

- Added `test_connection.py`.
- Loads environment variables from `.env`.
- Connects to Postgres using `DATABASE_URL`.
- Prints the Postgres version.
- Checks whether the `pgvector` extension is enabled.

### Environment Variables

The project currently expects these variables in `.env`:

```text
OPENAI_API_KEY=...
DATABASE_URL=...
```

## Current Project Files

```text
main.py              FastAPI application with health endpoint
chunking.py          PDF text extraction and text chunking helpers
embeddings.py        OpenAI embedding helper
test_connection.py   Postgres and pgvector connection check
.env                 Local environment variables
venv/                Local Python virtual environment
```

## Verified Locally

The following checks have been run:

```bash
venv/bin/python -m py_compile main.py chunking.py embeddings.py test_connection.py
```

The FastAPI health endpoint was also checked with FastAPI's test client and
returned:

```text
200 {'status': 'ok'}
```

## Notes

- The repository does not yet include a full ingestion pipeline.
- PDF extraction, chunking, embedding generation, and database connectivity are
  currently separate pieces.
- `embeddings.py` assumes `OPENAI_API_KEY` is already available in
  `os.environ`. Entrypoint scripts should load `.env` before using the embedding
  helper.
- No `requirements.txt`, `pyproject.toml`, or tests have been added yet.
