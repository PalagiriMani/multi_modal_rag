import os
import json
import numpy as np
import faiss
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

# Load local embedding model (already downloaded earlier)
model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")


def load_faiss(index_path="data/processed_chunks/faiss_index.index",
               meta_path="data/processed_chunks/text_metadata_with_summaries.json"):
    index = faiss.read_index(index_path)
    with open(meta_path, "r", encoding="utf-8") as f:
        metadata = json.load(f)
    return index, metadata


def embed_query(text):
    emb = model.encode([text], convert_to_numpy=True)[0]
    return emb.astype("float32")


def retrieve(query, k=5):
    index, metadata = load_faiss()
    q_emb = embed_query(query).reshape(1, -1)
    distances, indices = index.search(q_emb, k*5)   # get more candidates

    # Filter only text chunks
    filtered = []
    for dist, idx in zip(distances[0], indices[0]):
        md = metadata[idx]
        if md.get("type") == "text":   # keep only text chunks
            filtered.append({"distance": float(dist), "metadata": md})
        if len(filtered) == k:
            break

    # If no text chunks found, fallback to all
    if len(filtered) == 0:
        for dist, idx in zip(distances[0], indices[0][:k]):
            filtered.append({"distance": float(dist), "metadata": metadata[idx]})

    return filtered

