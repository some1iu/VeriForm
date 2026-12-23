
import json
import csv
import re
from pathlib import Path


ANNOTATION_DIR = Path("data/raw/annotations")
PREDICTION_DIR = Path("data/raw/ocr_predictions")
RESULT_DIR = Path("data/evaluation")


def normalise(text):
    """Standardise text before comparing it."""
    text = text.upper()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def edit_distance(reference, hypothesis):
    """Calculate Levenshtein edit distance."""
    previous = list(range(len(hypothesis) + 1))

    for i, ref_char in enumerate(reference, start=1):
        current = [i]

        for j, hyp_char in enumerate(hypothesis, start=1):
            cost = 0 if ref_char == hyp_char else 1

            current.append(min(
                current[j - 1] + 1,
                previous[j] + 1,
                previous[j - 1] + cost
            ))

        previous = current

    return previous[-1]


def get_ground_truth(annotation):
    """Reconstruct text from CORD's word-level annotations."""
    lines = []

    for line in annotation["valid_line"]:
        words = [
            word["text"]
            for word in line["words"]
        ]

        lines.append(" ".join(words))

    return " ".join(lines)


def evaluate():
    RESULT_DIR.mkdir(parents=True, exist_ok=True)

    results = []

    for annotation_path in sorted(ANNOTATION_DIR.glob("*.json")):
        receipt_id = annotation_path.stem
        prediction_path = PREDICTION_DIR / f"{receipt_id}.txt"

        if not prediction_path.exists():
            print(f"Missing prediction: {receipt_id}")
            continue

        with open(annotation_path, encoding="utf-8") as file:
            annotation = json.load(file)

        ground_truth = normalise(get_ground_truth(annotation))
        prediction = normalise(
            prediction_path.read_text(encoding="utf-8")
        )

        char_errors = edit_distance(ground_truth, prediction)
        word_errors = edit_distance(
            ground_truth.split(),
            prediction.split()
        )

        cer = char_errors / max(len(ground_truth), 1)
        wer = word_errors / max(len(ground_truth.split()), 1)
        exact_match = ground_truth == prediction

        results.append({
            "receipt_id": receipt_id,
            "cer": cer,
            "wer": wer,
            "exact_match": exact_match
        })

        print(
            f"{receipt_id}: CER={cer:.2%}, "
            f"WER={wer:.2%}, Exact={exact_match}"
        )

    if not results:
        print("No receipts could be evaluated.")
        return

    count = len(results)

    average_cer = sum(r["cer"] for r in results) / count
    average_wer = sum(r["wer"] for r in results) / count
    exact_rate = sum(r["exact_match"] for r in results) / count

    csv_path = RESULT_DIR / "baseline_results.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["receipt_id", "cer", "wer", "exact_match"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\n===== BASELINE EVALUATION =====")
    print(f"Receipts evaluated: {count}")
    print(f"Average CER: {average_cer:.2%}")
    print(f"Average WER: {average_wer:.2%}")
    print(f"Exact match rate: {exact_rate:.2%}")
    print(f"Results saved to: {csv_path}")


if __name__ == "__main__":
    evaluate()
