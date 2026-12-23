
import json
from pathlib import Path
from itertools import islice
from datasets import load_dataset

IMAGE_DIR = Path("data/raw/images")
ANNOTATION_DIR = Path("data/raw/annotations")

def export_samples():
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    ANNOTATION_DIR.mkdir(parents=True, exist_ok=True)

    dataset = load_dataset(
        "naver-clova-ix/cord-v2",
        split="validation",
        streaming=True
    )

    count = 0

    for index, sample in enumerate(islice(dataset, 30)):
        sample_id = f"receipt_{index:03d}"

        sample["image"].save(IMAGE_DIR / f"{sample_id}.png")

        annotation = json.loads(sample["ground_truth"])

        with open(
            ANNOTATION_DIR / f"{sample_id}.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(annotation, file, indent=4, ensure_ascii=False)

        count += 1
        print(f"Saved {sample_id}")

    print(f"\nExport complete: {count} receipts saved.")

if __name__ == "__main__":
    export_samples()
