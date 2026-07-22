from datetime import date
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.tenant import Tenant
from app.schemas.payment import PaymentCreate, PaymentUpdate


def create_payment(
    payment: PaymentCreate,
    db: Session
):
    """
    Create a rent payment.

    Business Rules
    ----------------
    1. Tenant must exist.
    2. Amount must be greater than 0.
    3. Duplicate payment for the same month is not allowed.
    """

    # Check tenant
    tenant = (
        db.query(Tenant)
        .filter(Tenant.id == payment.tenant_id)
        .first()
    )

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    # Amount validation
    if payment.amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Amount must be greater than zero."
        )

    # Duplicate payment check
    existing_payment = (
        db.query(Payment)
        .filter(
            Payment.tenant_id == payment.tenant_id,
            Payment.payment_month == payment.payment_month
        )
        .first()
    )

    if existing_payment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Payment already exists for this month."
        )

    # Status validation
    valid_status = [
        "Pending",
        "Paid",
        "Overdue"
    ]

    if payment.payment_status not in valid_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid payment status."
        )

    new_payment = Payment(
        tenant_id=payment.tenant_id,
        payment_month=payment.payment_month,
        amount=payment.amount,
        payment_date=payment.payment_date,
        payment_method=payment.payment_method,
        payment_status=payment.payment_status
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment


def get_all_payments(
    db: Session,
    page: int = 1,
    limit: int = 10
):
    skip = (page - 1) * limit

    payments = (
        db.query(Payment)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return payments


def get_payment(
    payment_id: int,
    db: Session
):
    payment = (
        db.query(Payment)
        .filter(Payment.id == payment_id)
        .first()
    )

    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    return payment

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.schemas.payment import PaymentUpdate


def update_payment(
    payment_id: int,
    payment: PaymentUpdate,
    db: Session
):
    db_payment = (
        db.query(Payment)
        .filter(Payment.id == payment_id)
        .first()
    )

    if not db_payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    update_data = payment.model_dump(exclude_unset=True)

    # Amount validation
    if "amount" in update_data:
        if update_data["amount"] <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Amount must be greater than zero."
            )

    # Status validation
    if "payment_status" in update_data:
        valid_status = ["Pending", "Paid", "Overdue"]

        if update_data["payment_status"] not in valid_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid payment status."
            )

    # Duplicate month validation
    if "payment_month" in update_data:

        duplicate = (
            db.query(Payment)
            .filter(
                Payment.tenant_id == db_payment.tenant_id,
                Payment.payment_month == update_data["payment_month"],
                Payment.id != payment_id
            )
            .first()
        )

        if duplicate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment already exists for this month."
            )

    # Update fields
    for key, value in update_data.items():
        setattr(db_payment, key, value)

    db.commit()
    db.refresh(db_payment)

    return db_payment


def delete_payment(
    payment_id: int,
    db: Session
):
    payment = (
        db.query(Payment)
        .filter(Payment.id == payment_id)
        .first()
    )

    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    db.delete(payment)
    db.commit()

    return {
        "message": "Payment deleted successfully."
    }

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.tenant import Tenant


def get_payment_history(
    tenant_id: int,
    db: Session
):
    """
    Get all payment history for a tenant.
    """

    tenant = (
        db.query(Tenant)
        .filter(Tenant.id == tenant_id)
        .first()
    )

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    payments = (
        db.query(Payment)
        .filter(Payment.tenant_id == tenant_id)
        .order_by(Payment.payment_date.desc())
        .all()
    )

    return payments


def get_overdue_payments(
    db: Session
):
    """
    Get all overdue rent payments.
    """

    overdue = (
        db.query(Payment)
        .filter(Payment.payment_status == "Overdue")
        .all()
    )

    return overdue


def get_paid_payments(
    db: Session
):
    """
    Get all paid payments.
    """

    return (
        db.query(Payment)
        .filter(Payment.payment_status == "Paid")
        .all()
    )


def get_pending_payments(
    db: Session
):
    """
    Get all pending payments.
    """

    return (
        db.query(Payment)
        .filter(Payment.payment_status == "Pending")
        .all()
    )


def payment_summary(
    db: Session
):
    """
    Dashboard Summary
    """

    total = db.query(Payment).count()

    paid = (
        db.query(Payment)
        .filter(Payment.payment_status == "Paid")
        .count()
    )

    pending = (
        db.query(Payment)
        .filter(Payment.payment_status == "Pending")
        .count()
    )

    overdue = (
        db.query(Payment)
        .filter(Payment.payment_status == "Overdue")
        .count()
    )

    total_collection = sum(
        payment.amount
        for payment in db.query(Payment)
        .filter(Payment.payment_status == "Paid")
        .all()
    )

    return {
        "total_payments": total,
        "paid_payments": paid,
        "pending_payments": pending,
        "overdue_payments": overdue,
        "total_collection": total_collection
    }