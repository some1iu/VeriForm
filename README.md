# VeriForm — Confidence-Aware Receipt Extraction and Verification

## Overview

VeriForm is a prototype receipt-processing pipeline that extracts monetary information from receipt images, checks the consistency of extracted values, and flags uncertain results for human review.

The project uses the CORD-v2 receipt dataset and Tesseract OCR.

## Pipeline

1. **Input:** Receipt image.
2. **OCR:** Tesseract extracts text using Indonesian and English language models (`ind+eng`).
3. **Extraction:** Rule-based parsing identifies monetary amounts and candidate total, cash and change values.
4. **Validation:** Independent rules check arithmetic consistency and missing fields.
5. **Human review:** Receipts with missing line items or validation warnings are flagged.
6. **Output:** Structured JSON containing OCR text, extracted values and validation results.

## Project Structure

```text
VeriForm/
├── data/
│   ├── raw/
│   │   ├── images/
│   │   ├── annotations/
│   │   └── ocr_predictions/
│   ├── processed/
│   │   └── results/
├── src/
│   ├── dataset/
│   ├── extraction/
│   │   └── receipt_parser.py
│   ├── ocr/
│   │   ├── engine.py
│   │   └── batch_ocr.py
│   ├── preprocessing/
│   ├── validation/
│   │   └── receipt_validator.py
│   └── pipeline.py
├── tests/
│   └── test_pipeline.py
├── docs/
├── notebooks/
└── README.md
```

## Dataset

- Dataset: [CORD-v2](https://huggingface.co/datasets/naver-clova-ix/cord-v2)
- Source: Hugging Face Datasets.
- Evaluation subset: 30 receipts from the validation split.
- Images and ground-truth annotations are stored separately.

## Installation

Requirements:
- Python 3.13
- Tesseract OCR 5.x
- Indonesian (`ind`) and English (`eng`) Tesseract language data.

Install Python dependencies:

```powershell
python -m pip install datasets Pillow pytesseract
```

## Running the Project

Export the receipt samples:

```powershell
python -m src.dataset.export_samples
```

Run batch OCR:

```powershell
python -m src.ocr.batch_ocr
```

Run the integrated pipeline:

```powershell
python -m src.pipeline
```

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

## Baseline Evaluation

Initial English Tesseract OCR evaluation on 30 receipts:

| Metric | Result |
|---|---:|
| Receipts evaluated | 30 |
| Average Character Error Rate (CER) | 56.00% |
| Average Word Error Rate (WER) | 76.69% |
| Exact match rate | 0.00% |

Results are saved in `data/evaluation/baseline_results.csv`.

## Validation Rules

The current validator checks:

- Whether a total amount is present.
- Whether cash and change values are available.
- Whether cash minus total equals change.
- Whether detected amounts are negative.
- Whether extracted line items add up to the total, when line items are available.

Receipts with missing line items or warnings are flagged for human review.

## Testing

Four automated unit tests currently cover:

- Monetary amount extraction.
- Valid arithmetic.
- Invalid arithmetic.
- Missing total values.

## Limitations and Future Work

- Current extraction focuses on monetary amounts; complete item names and quantities are not yet extracted.
- The parser uses simple rules and positional assumptions, so candidate fields can be incorrect.
- Arithmetic consistency does not guarantee OCR correctness.
- OCR confidence is not yet calibrated as a probability.
- The initial baseline uses English OCR on a dataset containing predominantly Indonesian receipts.
- The initial evaluation uses 30 receipts and reconstructed `valid_line` annotations; reading-order differences can affect CER and WER.
- Preprocessing comparison and full structured-field evaluation remain future work.
- Human review is represented by a flag; a dedicated review interface is not yet implemented.

## Current Status

A functional prototype has been implemented with dataset loading, OCR, monetary amount extraction, arithmetic validation, JSON output and automated tests.

The next development stage is improving field extraction, measuring preprocessing and language-model comparisons, and implementing a human-review interface.
