from decimal import Decimal
from uuid import uuid4

import pytest
from sqlalchemy.exc import IntegrityError

from backend.app.models.payment import (
    Merchant,
    Refund,
    Transaction,
)


def test_save_refund(db_session):
    merchant = Merchant(
        name="Test Merchant",
        email=f"{uuid4()}@example.com",
    )
    db_session.add(merchant)
    db_session.flush()

    payment = Transaction(
        merchant_id=merchant.id,
        amount=Decimal("1500.00"),
        status="SUCCESS",
    )
    db_session.add(payment)
    db_session.flush()

    refund = Refund(
        transaction_id=payment.id,
        amount=Decimal("500.00"),
        status="SUCCESS",
    )
    db_session.add(refund)
    db_session.flush()

    saved = db_session.get(Refund, refund.id)

    assert saved is not None
    assert saved.amount == Decimal("500.00")
    assert saved.transaction_id == payment.id


def test_invalid_transaction_reference(db_session):
    refund = Refund(
        transaction_id=-1,
        amount=Decimal("500.00"),
        status="SUCCESS",
    )
    db_session.add(refund)

    with pytest.raises(IntegrityError):
        db_session.flush()
