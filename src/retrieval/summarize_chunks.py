from ollama import chat
import json

MODEL = "qwen2:0.5b"   # tiny model works for summarizing small text

def summarize_text(text):
    prompt = f"""
    Summarize this text in 2–3 simple sentences:

    {text}
    """

    response = chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"].strip()


def main():
    chunks_path = "data/processed_chunks/text_metadata.json"

    with open(chunks_path, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    updated_chunks = []

    for c in chunks:
        text = c["content"]
        summary = summarize_text(text)
        c["summary"] = summary   # attach the summary
        updated_chunks.append(c)

    with open("data/processed_chunks/text_metadata_with_summaries.json", "w", encoding="utf-8") as f:
        json.dump(updated_chunks, f, indent=4)

    print("Summaries added to chunks.")


if __name__ == "__main__":
    main()
