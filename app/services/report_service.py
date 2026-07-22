from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.house import House
from app.models.payment import Payment


def search_houses(
    db: Session,
    location: str = None,
    house_type: str = None,
    page: int = 1,
    limit: int = 10
):
    query = db.query(House)

    if location:
        query = query.filter(
            House.address.ilike(f"%{location}%")
        )

    if house_type:
        query = query.filter(
            House.house_type.ilike(f"%{house_type}%")
        )

    skip = (page - 1) * limit

    return (
        query
        .offset(skip)
        .limit(limit)
        .all()
    )


def filter_house_status(
    db: Session,
    status: str,
    page: int = 1,
    limit: int = 10
):
    skip = (page - 1) * limit

    return (
        db.query(House)
        .filter(House.availability_status == status)
        .offset(skip)
        .limit(limit)
        .all()
    )


def payment_history(
    tenant_id: int,
    db: Session
):
    return (
        db.query(Payment)
        .filter(Payment.tenant_id == tenant_id)
        .all()
    )


def overdue_payments(
    db: Session
):
    return (
        db.query(Payment)
        .filter(Payment.payment_status == "Overdue")
        .all()
    )