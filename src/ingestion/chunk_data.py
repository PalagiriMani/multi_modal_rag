import os
import json
import pandas as pd

def load_text_chunks(text_file):
    chunks = []
    with open(text_file, "r", encoding="utf-8") as f:
        content = f.read()
    pages = content.split("--- Page ")
    
    for p in pages[1:]:
        page_num, text = p.split("---", 1)
        chunks.append({
            "type": "text",
            "page": page_num.strip(),
            "content": text.strip()
        })
    return chunks


def load_table_chunks(tables_folder):
    chunks = []
    for file in os.listdir(tables_folder):
        if file.endswith(".csv"):
            df = pd.read_csv(os.path.join(tables_folder, file))
            content = df.to_string()
            chunks.append({
                "type": "table",
                "file": file,
                "content": content
            })
    return chunks


def load_ocr_chunks(ocr_file):
    chunks = []
    with open(ocr_file, "r", encoding="utf-8") as f:
        content = f.read()
    sections = content.split("--- OCR for ")

    for s in sections[1:]:
        name, text = s.split("---", 1)
        chunks.append({
            "type": "image_ocr",
            "image": name.strip(),
            "content": text.strip()
        })
    return chunks


def save_final_chunks(chunks, output_file):
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)


if __name__ == "__main__":
    text_file = "data/processed_chunks/text_extracted.txt"
    tables_folder = "data/processed_chunks/tables"
    ocr_file = "data/processed_chunks/ocr_output.txt"
    output_file = "data/processed_chunks/final_chunks.json"

    all_chunks = []
    all_chunks.extend(load_text_chunks(text_file))
    all_chunks.extend(load_table_chunks(tables_folder))
    all_chunks.extend(load_ocr_chunks(ocr_file))

    save_final_chunks(all_chunks, output_file)

    print(f"Chunking complete. Total chunks: {len(all_chunks)}")
