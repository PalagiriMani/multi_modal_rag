import faiss
import numpy as np
import json

def load_index(index_path):
    return faiss.read_index(index_path)

def load_metadata(meta_path):
    with open(meta_path, "r", encoding="utf-8") as f:
        return json.load(f)

def search_query(query_embedding, index, metadata, k=5):
    """
    Performs a similarity search using FAISS.
    Returns top-k matching chunks.
    """
    query_embedding = np.array(query_embedding).reshape(1, -1)
    distances, indices = index.search(query_embedding, k)

    results = []
    for idx, dist in zip(indices[0], distances[0]):
        results.append({
            "distance": float(dist),
            "metadata": metadata[idx]
        })
    return results


if __name__ == "__main__":
    # Quick test
    index = load_index("data/processed_chunks/faiss_index.index")
    metadata = load_metadata("data/processed_chunks/text_metadata.json")

    print("FAISS index loaded successfully.")
