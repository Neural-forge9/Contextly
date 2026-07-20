# Contextly

Contextly is a minimal Retrieval-Augmented Generation (RAG) project. It can
ingest a PDF, split the extracted text into chunks, embed those chunks with
OpenAI, store them in Postgres using `pgvector`, retrieve relevant chunks for a
question, and generate a grounded answer from the retrieved context.

## Current Status

The project now has a working end-to-end RAG flow:

```text
PDF
 -> extract text
 -> chunk text
 -> create embeddings
 -> store chunks in Postgres
 -> embed a user question
 -> retrieve similar chunks with pgvector
 -> generate an answer from retrieved context
```

This has been verified with `sample.pdf`, retrieval smoke tests, and an
end-to-end query test.

## Architecture Preview

```text
Contextly/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── rag/
│       ├── __init__.py
│       ├── chunking.py
│       ├── embeddings.py
│       ├── generate.py
│       ├── ingest.py
│       └── retrieval.py
├── tests/
│   ├── __init__.py
│   ├── test_connection.py
│   ├── test_query.py
│   └── test_retrieval.py
├── data/
│   └── sample.pdf
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## Architecture Diagrams

### Indexing Pipeline

![RAG indexing pipeline](rag_indexing_pipeline.png)

### Query Pipeline

![RAG query pipeline](rag_query_pipeline.png)

## Completed So Far

### FastAPI App

- `main.py` creates the FastAPI application.
- `GET /health` returns a basic health check.
- `POST /upload` accepts a PDF upload and runs ingestion.
- `POST /query` accepts a question, retrieves relevant chunks, and returns an
  answer.

### PDF Extraction And Chunking

- `chunking.py` extracts text from PDFs using `pypdf`.
- `chunk_text()` splits extracted text into overlapping character-based chunks.
- Default chunking settings:

```text
chunk_size=1000
overlap=100
```

### Embeddings

- `embeddings.py` contains `get_embedding()`.
- It uses the OpenAI Python SDK.
- Current embedding model:

```text
text-embedding-3-small
```

### Ingestion

- `ingest.py` contains `ingest_pdf()`.
- It extracts PDF text, chunks it, creates an embedding for each chunk, and
  inserts each row into `document_chunks`.
- Stored fields:

```text
document_name
chunk_text
embedding
```

### Retrieval

- `retrieval.py` contains `retrieve_similar_chunks()`.
- It embeds the user question.
- It searches `document_chunks` by vector distance using `pgvector`.
- Results are ordered by nearest distance.

### Answer Generation

- `generate.py` contains `generate_answer()`.
- It builds a prompt from retrieved chunks and the user question.
- It uses `gpt-4o-mini` to answer only from the provided context.

### Smoke Tests

- `test_connection.py` checks Postgres connectivity and whether `pgvector` is
  enabled.
- `test_retrieval.py` retrieves similar chunks for a sample question.
- `test_query.py` runs retrieval and answer generation together.

## Project Files

```text
app/
  main.py            FastAPI app and API endpoints
  rag/
    chunking.py      PDF extraction and chunking helpers
    embeddings.py    OpenAI embedding helper
    ingest.py        PDF ingestion pipeline
    retrieval.py     Vector similarity retrieval helper
    generate.py      Context-grounded answer generation
tests/
  test_connection.py Postgres and pgvector connection smoke test
  test_retrieval.py  Retrieval smoke test
  test_query.py      End-to-end query smoke test
data/
  sample.pdf         Small PDF fixture used for local testing
.env                 Local environment variables, not committed
requirements.txt     Python dependencies
venv/                Local virtual environment, not committed
```

## Environment Variables

Create a local `.env` file with:

```text
OPENAI_API_KEY=...
DATABASE_URL=...
```

`app/rag/embeddings.py` assumes `OPENAI_API_KEY` is already available in
`os.environ`. Entrypoint modules such as `app/rag/ingest.py`,
`app/rag/retrieval.py`, and `app/rag/generate.py` load `.env` before using the
OpenAI helper.

## Running The Current Flow

Check the database connection:

```bash
python -m tests.test_connection
```

Ingest the sample PDF:

```bash
python -m app.rag.ingest
```

Expected result:

```text
Extracted 2 chunks from sample.pdf
Inserted chunk 1/2
Inserted chunk 2/2
Done!
```

Test retrieval:

```bash
python -m tests.test_retrieval
```

Test retrieval plus answer generation:

```bash
python -m tests.test_query
```

Expected answer shape:

```text
Retrieved 2 chunks

Question: How does RAG reduce hallucination?

Answer: RAG reduces hallucination by grounding answers in real source material.
```

Run the API locally:

```bash
uvicorn app.main:app --reload
```

## Verification

Syntax and import checks:

```bash
venv/bin/python -m py_compile app/main.py app/rag/chunking.py app/rag/embeddings.py app/rag/ingest.py app/rag/retrieval.py app/rag/generate.py tests/test_connection.py tests/test_retrieval.py tests/test_query.py
venv/bin/python -c "import app.main; import app.rag.ingest; import app.rag.retrieval; import app.rag.generate; import tests.test_retrieval; import tests.test_query; print('imports ok')"
```

## Notes

- The current chunking strategy is character-based, so chunks can start or end
  in the middle of words or sentences.
- `data/sample.pdf` is included as a small local test fixture.
- `.env`, `venv/`, Python caches, and temporary upload files are ignored by Git.
- `requirements.txt` has been added for the current direct Python dependencies.
- No `pyproject.toml` or formal test suite has been added yet.
