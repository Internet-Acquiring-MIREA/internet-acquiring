from decimal import Decimal

from pydantic import BaseModel, Field


class RefundRequest(BaseModel):
    transaction_id: int = Field(gt=0)
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
