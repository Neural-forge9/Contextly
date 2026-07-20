# test_retrieval.py
import asyncio
from app.rag.retrieval import retrieve_similar_chunks

async def main():
    question = "How does RAG reduce hallucination?"
    results = await retrieve_similar_chunks(question, top_k=1)

    print(f"Question: {question}\n")
    for i, row in enumerate(results):
        print(f"--- Match {i + 1} (distance: {row['distance']:.4f}) ---")
        print(row['chunk_text'])
        print()

if __name__ == "__main__":
    asyncio.run(main())
