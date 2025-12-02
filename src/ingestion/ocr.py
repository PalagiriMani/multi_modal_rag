import pytesseract
from PIL import Image
import os

def run_ocr_on_images(image_folder, output_file):
    """
    Runs Tesseract OCR on all extracted images and saves text output.
    """
    results = []

    for img_name in os.listdir(image_folder):
        if img_name.lower().endswith((".png", ".jpg", ".jpeg")):
            img_path = os.path.join(image_folder, img_name)

            try:
                text = pytesseract.image_to_string(Image.open(img_path))
            except Exception as e:
                text = f"Error reading image: {e}"

            results.append({
                "image": img_name,
                "text": text.strip()
            })

    with open(output_file, "w", encoding="utf-8") as f:
        for r in results:
            f.write(f"--- OCR for {r['image']} ---\n")
            f.write(r["text"])
            f.write("\n\n")

    return len(results)


if __name__ == "__main__":
    image_folder = "data/processed_chunks/images"
    output_file = "data/processed_chunks/ocr_output.txt"

    count = run_ocr_on_images(image_folder, output_file)
    print(f"OCR completed for {count} images.")
