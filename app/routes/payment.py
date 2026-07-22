from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import (
    get_current_user,
    admin_or_owner
)
from app.models.user import User
from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse
)
from app.services.payment_service import (
    create_payment,
    get_all_payments,
    get_payment,
    update_payment,
    delete_payment,
    get_payment_history,
    get_overdue_payments,
    payment_summary
)

router = APIRouter(
    prefix="/payments",
    tags=["Payment Management"]
)


@router.post(
    "",
    response_model=PaymentResponse
)
def create(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return create_payment(payment, db)


@router.get(
    "",
    response_model=List[PaymentResponse]
)
def get_all(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_payments(
        db,
        page,
        limit
    )


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse
)
def get_one(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_payment(
        payment_id,
        db
    )


@router.put(
    "/{payment_id}",
    response_model=PaymentResponse
)
def update(
    payment_id: int,
    payment: PaymentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return update_payment(
        payment_id,
        payment,
        db
    )


@router.delete("/{payment_id}")
def delete(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return delete_payment(
        payment_id,
        db
    )


@router.get(
    "/history/{tenant_id}",
    response_model=List[PaymentResponse]
)
def payment_history(
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_payment_history(
        tenant_id,
        db
    )


@router.get("/overdue")
def overdue_payments(
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return get_overdue_payments(db)


@router.get("/summary")
def summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return payment_summary(db)