
def validate_receipt(receipt):
    errors = []
    warnings = []

    amounts = receipt.get("detected_amounts", [])
    total = receipt.get("total")
    cash = receipt.get("cash")
    change = receipt.get("change")
    line_items = receipt.get("line_items", [])

    # Check required fields.
    if total is None:
        errors.append("Total amount missing")

    if cash is None:
        warnings.append("Cash amount missing")

    if change is None:
        warnings.append("Change amount missing")

    # Check arithmetic consistency.
    if cash is not None and total is not None and change is not None:
        if cash - total != change:
            errors.append("Cash - total does not equal change")
        # Check whether candidate item amounts add up to the total.
    if len(amounts) >= 4 and total is not None:
        candidate_item_amounts = amounts[:-3]

        if sum(candidate_item_amounts) != total:
            errors.append(
                "Candidate item amounts do not add up to total"
            )   
    # Check detected amounts.
    if any(amount < 0 for amount in amounts):
        errors.append("Negative amount detected")

    # Check line-item consistency if line items are available.
    if line_items and total is not None:
        item_sum = sum(
            item["quantity"] * item["price"]
            for item in line_items
        )

        if item_sum != total:
            errors.append("Line item sum does not equal total")

    # Missing line items mean the receipt needs human review.
    if not line_items:
        warnings.append("Line items not extracted")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "review_required": len(errors) > 0 or len(warnings) > 0
    }


if __name__ == "__main__":
    sample = {
        "line_items": [],
        "detected_amounts": [16500, 13000, 16000, 45500, 50000, 4500],
        "total": 45500,
        "cash": 50000,
        "change": 4500
    }

    print(validate_receipt(sample))

