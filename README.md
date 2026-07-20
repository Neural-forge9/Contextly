# RAG Project

This repository contains a minimal Retrieval-Augmented Generation (RAG)
application that can ingest a PDF, store embedded text chunks in Postgres with
`pgvector`, retrieve relevant chunks for a question, and generate a grounded
answer.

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

### PDF Ingestion

- Added `ingest_pdf()` in `ingest.py`.
- Extracts PDF text.
- Splits the text into chunks.
- Generates an embedding for each chunk.
- Inserts `document_name`, `chunk_text`, and `embedding` into the
  `document_chunks` table.

### Database Connection Check

- Added `test_connection.py`.
- Loads environment variables from `.env`.
- Connects to Postgres using `DATABASE_URL`.
- Prints the Postgres version.
- Checks whether the `pgvector` extension is enabled.

### Retrieval

- Added `retrieve_similar_chunks()` in `retrieval.py`.
- Embeds the user question.
- Searches stored document chunks by vector similarity.
- Returns the most similar chunks ordered by distance.

### Answer Generation

- Added `generate_answer()` in `generate.py`.
- Builds a prompt from retrieved chunks and the user question.
- Uses `gpt-4o-mini` to answer using only the retrieved context.

### API Endpoints

- Added `POST /upload` in `main.py` to ingest an uploaded PDF.
- Added `POST /query` in `main.py` to retrieve relevant chunks and generate an
  answer.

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
ingest.py            PDF ingestion pipeline
retrieval.py         Vector similarity retrieval helper
generate.py          Answer generation helper
test_connection.py   Postgres and pgvector connection check
test_retrieval.py    Retrieval smoke test
test_query.py        End-to-end query smoke test
.env                 Local environment variables
venv/                Local Python virtual environment
```

## Verified Locally

The following checks have been run:

```bash
venv/bin/python -m py_compile main.py chunking.py embeddings.py ingest.py retrieval.py generate.py test_connection.py test_retrieval.py test_query.py
```

The FastAPI health endpoint was also checked with FastAPI's test client and
returned:

```text
200 {'status': 'ok'}
```

## Notes

- The repository now includes a minimal ingestion, retrieval, and answer
  generation flow.
- `embeddings.py` assumes `OPENAI_API_KEY` is already available in
  `os.environ`. Entrypoint scripts should load `.env` before using the embedding
  helper.
- No `requirements.txt`, `pyproject.toml`, or tests have been added yet.
