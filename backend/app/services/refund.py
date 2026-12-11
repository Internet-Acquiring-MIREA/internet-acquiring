from decimal import Decimal


def validate_refund(
    transaction_amount: Decimal,
    transaction_status: str,
    refund_amount: Decimal,
    already_refunded: Decimal = Decimal("0"),
) -> bool:

    if transaction_status != "SUCCESS":
        raise ValueError("Transaction is not successful")

    if refund_amount <= 0:
        raise ValueError("Refund amount must be positive")

    available_amount = transaction_amount - already_refunded

    if refund_amount > available_amount:
        raise ValueError("Refund exceeds available amount")

    return True
