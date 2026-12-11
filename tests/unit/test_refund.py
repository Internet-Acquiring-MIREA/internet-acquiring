from decimal import Decimal

import pytest

from backend.app.services.refund import validate_refund


@pytest.mark.parametrize(
    "status, refunded, amount, expected_error",
    [
        ("SUCCESS", "0", "500", None),
        ("SUCCESS", "0", "-100", "must be positive"),
        ("SUCCESS", "0", "0", "must be positive"),
        ("SUCCESS", "0", "2000", "exceeds available"),
        ("FAILED", "0", "500", "not successful"),
        ("SUCCESS", "1200", "500", "exceeds available"),
    ],
    ids=[
        "TC-001-valid-refund",
        "TC-002-negative-amount",
        "TC-003-zero-amount",
        "TC-004-excessive-amount",
        "TC-005-failed-transaction",
        "TC-006-cumulative-refund",
    ],
)
def test_validate_refund(status, refunded, amount, expected_error):
    arguments = {
        "transaction_amount": Decimal("1500"),
        "transaction_status": status,
        "refund_amount": Decimal(amount),
        "already_refunded": Decimal(refunded),
    }

    if expected_error is None:
        assert validate_refund(**arguments) is True
    else:
        with pytest.raises(ValueError, match=expected_error):
            validate_refund(**arguments)
