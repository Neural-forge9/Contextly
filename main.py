import os
import shutil

from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from ingest import ingest_pdf
from retrieval import retrieve_similar_chunks
from generate import generate_answer

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    await ingest_pdf(temp_path, file.filename)

    os.remove(temp_path)
    return {"message": f"'{file.filename}' ingested successfully"}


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
