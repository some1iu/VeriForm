
import unittest

from src.extraction.receipt_parser import extract_receipt
from src.validation.receipt_validator import validate_receipt


class TestVeriForm(unittest.TestCase):

    def test_amount_extraction(self):
        text = """
        16,500
        13,000
        16,000
        45,500
        50,000
        4,500
        """
        result = extract_receipt(text)

        self.assertEqual(
            result["detected_amounts"],
            [16500, 13000, 16000, 45500, 50000, 4500]
        )

    def test_valid_arithmetic(self):
        receipt = {
            "line_items": [],
            "detected_amounts": [45500, 50000, 4500],
            "total": 45500,
            "cash": 50000,
            "change": 4500
        }

        result = validate_receipt(receipt)

        self.assertTrue(result["valid"])
        self.assertEqual(result["errors"], [])

    def test_invalid_arithmetic(self):
        receipt = {
            "line_items": [],
            "detected_amounts": [45500, 50000, 5000],
            "total": 45500,
            "cash": 50000,
            "change": 5000
        }

        result = validate_receipt(receipt)

        self.assertFalse(result["valid"])
        self.assertIn(
            "Cash - total does not equal change",
            result["errors"]
        )

    def test_missing_total(self):
        receipt = {
            "line_items": [],
            "detected_amounts": [],
            "total": None,
            "cash": 50000,
            "change": 4500
        }

        result = validate_receipt(receipt)

        self.assertFalse(result["valid"])
        self.assertIn("Total amount missing", result["errors"])


if __name__ == "__main__":
    unittest.main()
