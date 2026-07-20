import os
import asyncio
from dotenv import load_dotenv
import asyncpg

load_dotenv()

from app.rag.chunking import chunk_text, extract_text_from_pdf
from app.rag.embeddings import get_embedding

async def ingest_pdf(file_path: str, document_name: str):
    # Extract text from the PDF
    text = extract_text_from_pdf(file_path)
    chunks =  chunk_text(text)
    print(f"Extracted {len(chunks)} chunks from {document_name}")

    conn = await asyncpg.connect(os.environ["DATABASE_URL"])

    for i, chunk in enumerate(chunks):
        embedding = get_embedding(chunk)
        await conn.execute(
            """
            INSERT INTO document_chunks (document_name, chunk_text, embedding)
            VALUES ($1, $2, $3)
            """,
            document_name,
            chunk,
            str(embedding)
        )
        print(f"Inserted chunk {i + 1}/{len(chunks)}")

    await conn.close()
    print("Done!")

if __name__ == "__main__":
    asyncio.run(ingest_pdf("data/sample.pdf", "sample.pdf"))
