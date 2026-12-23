
import json
from datasets import load_dataset


DATASET_NAME = "naver-clova-ix/cord-v2"


def load_first_sample(split="validation"):
    """
    Stream CORD-v2 and return its first receipt
    with the parsed ground-truth annotation.
    """
    # Load the dataset in streaming mode to avoid downloading the entire dataset.
    dataset = load_dataset(
        DATASET_NAME,
        split=split,
        streaming=True
    )
    #function to get the first sample from the dataset
    sample = next(iter(dataset))

    # ground_truth is stored as a JSON string.
    ground_truth = json.loads(sample["ground_truth"])

    return {
        "image": sample["image"],
        "ground_truth": ground_truth
    }


if __name__ == "__main__":
    sample = load_first_sample()

    print("Successfully loaded one CORD receipt!")
    print("Image size:", sample["image"].size)
    print("Annotation sections:", list(sample["ground_truth"].keys()))

    print("\nParsed receipt data:")
    print(
        json.dumps(
            sample["ground_truth"]["gt_parse"],
            indent=4
        )
    )
print("\nFirst 5 word-level annotations:")

for line in sample["ground_truth"]["valid_line"][:5]:
    print(line)
