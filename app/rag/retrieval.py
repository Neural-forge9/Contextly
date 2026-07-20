import os
from dotenv import load_dotenv
import asyncpg

load_dotenv()

from app.rag.embeddings import get_embedding

async def retrieve_similar_chunks(question: str, top_k: int=3) -> list[dict]:
    """Embeds the question and returns the top_k most similar chunks from the database."""
    question_embedding = get_embedding(question)

    conn = await asyncpg.connect(os.environ["DATABASE_URL"])

    rows = await conn.fetch(
        """
        SELECT chunk_text, document_name, embedding <=> $1 AS distance
        FROM document_chunks
        ORDER BY distance ASC
        LIMIT $2
        """,
        str(question_embedding),
        top_k
    )

    await conn.close()

    return [dict(row) for row in rows]
