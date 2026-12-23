import pytesseract
import os
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

os.environ["TESSDATA_PREFIX"] = (
    r"C:\Users\kanga\tessdata"
)

from pathlib import Path
import pytesseract
from PIL import Image

# Tesseract installation location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = Image.open(image_path).convert("RGB")

    text = pytesseract.image_to_string(
        image,
        lang="ind+eng",
    )

    return text


if __name__ == "__main__":
    image_path = "data/raw/images/receipt_000.png"

    result = extract_text(image_path)

    print("BASELINE OCR RESULT")
    print("===================")
    print(result)
