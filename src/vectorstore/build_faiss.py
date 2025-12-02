import faiss
import numpy as np
import json

def load_embeddings(vector_file, meta_file):
    vectors = np.load(vector_file)
    with open(meta_file, "r", encoding="utf-8") as f:
        metadata = json.load(f)
    return vectors, metadata


def build_faiss_index(vectors, output_file="data/processed_chunks/faiss_index.index"):
    dim = vectors.shape[1]  # embedding dimensions
    index = faiss.IndexFlatL2(dim)  # L2 distance search
    index.add(vectors)
    faiss.write_index(index, output_file)
    return index


if __name__ == "__main__":
    vector_file = "data/processed_chunks/text_vectors.npy"
    meta_file = "data/processed_chunks/text_metadata.json"

    vectors, metadata = load_embeddings(vector_file, meta_file)

    index = build_faiss_index(vectors)

    print("FAISS index created and saved successfully.")
