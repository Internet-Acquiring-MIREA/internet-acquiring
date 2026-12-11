from fastapi import APIRouter, HTTPException
from sqlalchemy import func, select

from backend.app.core.database import SessionLocal
from backend.app.models.payment import Refund, Transaction
from backend.app.schemas.refund import RefundRequest
from backend.app.services.refund import validate_refund

router = APIRouter(tags=["Refunds"])


@router.post("/refunds", status_code=201)
def create_refund(request: RefundRequest):
    with SessionLocal.begin() as db:
        transaction = db.get(
            Transaction,
            request.transaction_id,
            with_for_update=True,
        )

        if transaction is None:
            raise HTTPException(
                status_code=404,
                detail="Transaction not found",
            )

        already_refunded = db.scalar(
            select(func.coalesce(func.sum(Refund.amount), 0)).where(
                Refund.transaction_id == transaction.id,
                Refund.status == "SUCCESS",
            )
        )

        try:
            validate_refund(
                transaction_amount=transaction.amount,
                transaction_status=transaction.status,
                refund_amount=request.amount,
                already_refunded=already_refunded,
            )
        except ValueError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error),
            ) from error

        refund = Refund(
            transaction_id=transaction.id,
            amount=request.amount,
            status="SUCCESS",
        )

        db.add(refund)
        db.flush()

        return {
            "id": refund.id,
            "transaction_id": refund.transaction_id,
            "amount": str(refund.amount),
            "status": refund.status,
        }
