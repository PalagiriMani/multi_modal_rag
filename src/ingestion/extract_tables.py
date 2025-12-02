import pdfplumber
import pandas as pd
import os

def extract_tables_from_pdf(pdf_path):
    """
    Extracts tables from a PDF using pdfplumber.
    Returns a list of {page_num: int, table: DataFrame}
    """
    extracted_tables = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            tables = page.extract_tables()

            for table in tables:
                df = pd.DataFrame(table)
                extracted_tables.append({
                    "page_num": page_num + 1,
                    "table": df
                })

    return extracted_tables


if __name__ == "__main__":
    input_pdf = "data/raw_docs/qatar_document.pdf"
    output_folder = "data/processed_chunks/tables"

    os.makedirs(output_folder, exist_ok=True)

    tables = extract_tables_from_pdf(input_pdf)

    for i, t in enumerate(tables):
        file_path = f"{output_folder}/table_page{t['page_num']}_{i+1}.csv"
        t["table"].to_csv(file_path, index=False)

    print(f"Extracted {len(tables)} tables successfully.")
