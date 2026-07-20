# test_query.py
import asyncio
from app.rag.generate import generate_answer
from app.rag.retrieval import retrieve_similar_chunks

async def main():
    question = "How does RAG reduce hallucination?"

    chunks = await retrieve_similar_chunks(question, top_k=3)
    print(f"Retrieved {len(chunks)} chunks\n")

    answer = generate_answer(question, chunks)
    print(f"Question: {question}\n")
    print(f"Answer: {answer}")

if __name__ == "__main__":
    asyncio.run(main())
