import fitz  # PyMuPDF
import pytesseract
from pdf2image import convert_from_path
import cv2
import numpy as np


def extract_text_from_pdf(pdf_path):
    """
    Tries normal text extraction first.
    Falls back to OCR if no text found.
    """
    text = ""

    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()

    if len(text.strip()) > 50:
        print("Text-based PDF detected")
        return text

    print("Scanned PDF detected, switching to OCR...")
    return extract_text_with_ocr(pdf_path)

def preprocess_image(img):
    """
    Improve OCR accuracy
    """
    gray = cv2.cvtColor(np.array(img), cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
    return gray


def extract_text_with_ocr(pdf_path):
    images = convert_from_path(pdf_path, dpi=300)
    full_text = ""

    for i, img in enumerate(images):
        processed_img = preprocess_image(img)
        page_text = pytesseract.image_to_string(processed_img, lang="eng")
        full_text += f"\n--- Page {i+1} ---\n"
        full_text += page_text

    return full_text


if __name__ == "__main__":
    pdf_path = "FIR Sample.pdf"

    extracted_text = extract_text_from_pdf(pdf_path)

    print("\n Extracted FIR Text:\n")
    print(extracted_text)

    # Save raw text
    with open("fir_raw_text.txt", "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print("\nText saved to fir_raw_text.txt")
