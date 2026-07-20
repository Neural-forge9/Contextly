# generate.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def build_prompt(question: str, chunks: list[dict]) -> str:
    """Combines retrieved chunks and the question into a single prompt."""
    context = "\n\n---\n\n".join(chunk["chunk_text"] for chunk in chunks)

    prompt = f"""Answer the question using ONLY the context below. \
If the context doesn't contain enough information to answer, say "I don't know based on the provided context."

Context:
{context}

Question: {question}

Answer:"""
    return prompt


def generate_answer(question: str, chunks: list[dict]) -> str:
    """Sends the prompt to the LLM and returns the generated answer."""
    prompt = build_prompt(question, chunks)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content