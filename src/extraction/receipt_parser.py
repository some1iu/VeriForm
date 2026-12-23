
import re


def extract_amounts(ocr_text):
    """
    Extract numeric amounts from OCR text.
    Handles common receipt formats such as 16,500 and 45.500.
    """
    amounts = []

    for line in ocr_text.splitlines():
        line = line.strip()

        if not line:
            continue

        matches = re.findall(r"(?<!\d)\d{1,3}(?:[,\.]\d{3})+(?!\d)", line)

        for match in matches:
            try:
                value = int(match.replace(",", "").replace(".", ""))
                amounts.append(value)
            except ValueError:
                continue

    return amounts


def extract_receipt(ocr_text):
    amounts = extract_amounts(ocr_text)

    return {
        "line_items": [],
        "detected_amounts": amounts,
        "total": amounts[-3] if len(amounts) >= 3 else None,
        "cash": amounts[-2] if len(amounts) >= 2 else None,
        "change": amounts[-1] if len(amounts) >= 1 else None,
        "review_required": True
    }


if __name__ == "__main__":
    sample = """
    16,500
    13,000
    16,000
    45,500
    50,000
    4,500
    """

    print(extract_receipt(sample))
