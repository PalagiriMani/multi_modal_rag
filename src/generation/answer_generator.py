from src.retrieval.retriever import retrieve
from ollama import chat

def build_context(retrieved_chunks):
    """
    Combine retrieved chunks into a single context string with citations.
    """
    parts = []
    for i, r in enumerate(retrieved_chunks, start=1):
        md = r["metadata"]
        
        if md.get("type") == "text":
            cite = f"Page {md.get('page')}"
        elif md.get("type") == "table":
            cite = f"Table {md.get('file')}"
        else:
            cite = f"Image {md.get('image', 'unknown')}"

        snippet = md.get("summary", md.get("content", ""))[:500]

        
        parts.append(f"[{i}] Source: {cite}\n{snippet}\n")

    return "\n".join(parts)


def generate_answer(question, k=5):
    retrieved = retrieve(question, k=k)
    context = build_context(retrieved)

    prompt = f"""
You are a helpful assistant working with text chunks from an official Qatar IMF document.

Your tasks:
1. Read the SOURCES.
2. Identify key ideas that answer the QUESTION.
3. Generate a clear and short answer.
4. Cite the sources using [number].

DO NOT:
- Repeat the sources.
- Say 'I don't know' unless truly no source answers the question.
- Copy long text directly.
- List sources without giving an answer.

QUESTION:
{question}

SOURCES:
{context}

Now write a short and meaningful answer with citations.
"""


    response = chat(
    model="qwen2:0.5b",
    messages=[
        {"role": "user", "content": prompt}
    ]
)


    answer = response["message"]["content"]
    return answer, retrieved
