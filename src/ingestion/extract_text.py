import fitz  # PyMuPDF
import os

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from all pages of a PDF using PyMuPDF.
    Returns a list of dictionaries: [{page_num: int, text: str}, ...]
    """
    doc = fitz.open(pdf_path)
    extracted_pages = []

    for page_num, page in enumerate(doc):
        text = page.get_text("text")
        extracted_pages.append({
            "page_num": page_num + 1,
            "text": text.strip()
        })

    return extracted_pages


if __name__ == "__main__":
    input_pdf = "data/raw_docs/qatar_document.pdf"
    output_file = "data/processed_chunks/text_extracted.txt"


    pages = extract_text_from_pdf(input_pdf)

    os.makedirs("../../data/processed_chunks", exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        for p in pages:
            f.write(f"--- Page {p['page_num']} ---\n")
            f.write(p['text'])
            f.write("\n\n")

    print("Text extraction complete.")
