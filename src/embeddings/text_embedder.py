from sentence_transformers import SentenceTransformer
import json
import numpy as np
import os

def load_chunks(json_file):
    with open(json_file, "r", encoding="utf-8") as f:
        return json.load(f)

def embed_text_chunks(chunks, model_name="sentence-transformers/all-mpnet-base-v2"):
    """
    Embeds only TEXT and TABLE chunks (image OCR also treated as text).
    Returns embedding vectors and metadata.
    """
    model = SentenceTransformer(model_name)
    
    texts = []
    metadata = []

    for c in chunks:
        content = c["content"].strip()
        texts.append(content)
        metadata.append(c)

    embeddings = model.encode(texts, convert_to_numpy=True)

    return embeddings, metadata


def save_embeddings(embeddings, metadata, vector_file, meta_file):
    np.save(vector_file, embeddings)
    with open(meta_file, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4)


if __name__ == "__main__":
    chunks_file = "data/processed_chunks/final_chunks.json"
    vector_output = "data/processed_chunks/text_vectors.npy"
    meta_output = "data/processed_chunks/text_metadata.json"

    chunks = load_chunks(chunks_file)

    embeddings, metadata = embed_text_chunks(chunks)

    save_embeddings(embeddings, metadata, vector_output, meta_output)

    print("Text embeddings created successfully.")
