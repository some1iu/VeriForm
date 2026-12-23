
from pathlib import Path
from src.ocr.engine import extract_text

IMAGE_DIR = Path("data/raw/images")
OUTPUT_DIR = Path("data/raw/ocr_predictions")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    images = sorted(IMAGE_DIR.glob("*.png"))

    successful = 0
    failed = 0

    for image_path in images:
        try:
            text = extract_text(image_path)

            output_path = OUTPUT_DIR / f"{image_path.stem}.txt"
            output_path.write_text(text, encoding="utf-8")

            successful += 1
            print(f"OCR completed: {image_path.name}")

        except Exception as error:
            failed += 1
            print(f"Failed: {image_path.name} - {error}")

    print("\n===== BATCH OCR SUMMARY =====")
    print(f"Images found: {len(images)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    main()
