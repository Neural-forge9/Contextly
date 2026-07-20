from pathlib import Path
import shutil

from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from app.rag.generate import generate_answer
from app.rag.ingest import ingest_pdf
from app.rag.retrieval import retrieve_similar_chunks

app = FastAPI()
DATA_DIR = Path("data")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    DATA_DIR.mkdir(exist_ok=True)
    filename = Path(file.filename or "upload.pdf").name
    temp_path = DATA_DIR / f"temp_{filename}"

    try:
        with temp_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        await ingest_pdf(str(temp_path), filename)
    finally:
        temp_path.unlink(missing_ok=True)

    return {"message": f"'{filename}' ingested successfully"}


class QueryRequest(BaseModel):
    question: str


@app.post("/query")
async def query_documents(request: QueryRequest):
    chunks = await retrieve_similar_chunks(request.question, top_k=3)
    answer = generate_answer(request.question, chunks)

    return {
        "question": request.question,
        "answer": answer,
        "sources": list(set(chunk["document_name"] for chunk in chunks))
    }
