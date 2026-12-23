
import json
from pathlib import Path

from src.ocr.engine import extract_text
from src.extraction.receipt_parser import extract_receipt
from src.validation.receipt_validator import validate_receipt


def process_receipt(image_path):
    # Step 1: OCR
    ocr_text = extract_text(image_path)

    # Step 2: Extract structured fields
    receipt = extract_receipt(ocr_text)

    # Step 3: Validate extracted fields
    validation = validate_receipt(receipt)

    return {
        "source": str(image_path),
        "ocr_text": ocr_text,
        "extracted_data": receipt,
        "validation": validation
    }


if __name__ == "__main__":
    image_path = Path("data/raw/images/receipt_000.png")

    result = process_receipt(image_path)

    output_dir = Path("data/processed/results")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "receipt_000.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print("===== VERIFORM PIPELINE =====")
    print(json.dumps(result, indent=4, ensure_ascii=False))
    print(f"\nSaved result to: {output_path}")
