from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import mapped_column

from backend.app.core.database import Base


class Merchant(Base):
    __tablename__ = "merchants"

    id = mapped_column(primary_key=True, autoincrement=True, type_=Integer)
    name = mapped_column(String(100), nullable=False)
    email = mapped_column(String(150), unique=True, nullable=False)


class Transaction(Base):
    __tablename__ = "transactions"

    id = mapped_column(primary_key=True, autoincrement=True, type_=Integer)
    merchant_id = mapped_column(ForeignKey("merchants.id"), nullable=False)
    amount = mapped_column(Numeric(12, 2), nullable=False)
    status = mapped_column(String(20), nullable=False)

class Refund(Base):
    __tablename__ = "refunds"

    id = mapped_column(Integer, primary_key=True)
    transaction_id = mapped_column(
        ForeignKey("transactions.id"), nullable=False
    )
    amount = mapped_column(Numeric(12, 2), nullable=False)
    status = mapped_column(String(20), nullable=False)
