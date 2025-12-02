import fitz  # PyMuPDF
import os

def extract_images_from_pdf(pdf_path, output_folder):
    """
    Extracts all images from a PDF and saves them as PNG files.
    """
    os.makedirs(output_folder, exist_ok=True)
    doc = fitz.open(pdf_path)

    img_count = 0

    for page_num in range(len(doc)):
        page = doc[page_num]
        images = page.get_images(full=True)

        for img_index, img in enumerate(images):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)

            img_count += 1
            img_path = f"{output_folder}/image_page{page_num+1}_{img_index+1}.png"

            if pix.alpha:  
                pix = fitz.Pixmap(fitz.csRGB, pix)

            pix.save(img_path)

    return img_count


if __name__ == "__main__":
    input_pdf = "data/raw_docs/qatar_document.pdf"
    output_folder = "data/processed_chunks/images"

    count = extract_images_from_pdf(input_pdf, output_folder)
    print(f"Extracted {count} images successfully.")
