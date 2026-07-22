from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.house import House
from app.models.tenant import Tenant
from app.models.payment import Payment


router = APIRouter()


@router.get("/summary")
def rental_summary(db: Session = Depends(get_db)):
    total_houses = db.query(House).count()

    total_tenants = db.query(Tenant).count()

    total_payments = db.query(Payment).count()

    total_rent_amount = (
        db.query(Payment)
        .with_entities(Payment.amount)
        .all()
    )

    collected_amount = sum(
        payment[0] for payment in total_rent_amount
    ) if total_rent_amount else 0


    return {
        "total_houses": total_houses,
        "total_tenants": total_tenants,
        "total_payments": total_payments,
        "total_collected_amount": collected_amount
    }


@router.get("/houses")
def house_report(db: Session = Depends(get_db)):

    houses = db.query(House).all()

    result = []

    for house in houses:
        tenant_count = (
            db.query(Tenant)
            .filter(Tenant.house_id == house.id)
            .count()
        )

        result.append({
            "house_id": house.id,
            "house_name": house.name,
            "tenant_count": tenant_count
        })

    return result


@router.get("/tenants")
def tenant_report(db: Session = Depends(get_db)):

    tenants = db.query(Tenant).all()

    return [
        {
            "tenant_id": tenant.id,
            "name": tenant.name,
            "email": tenant.email,
            "phone": tenant.phone,
            "house_id": tenant.house_id,
            "move_in_date": tenant.move_in_date,
            "agreement_end_date": tenant.agreement_end_date
        }
        for tenant in tenants
    ]


@router.get("/payments")
def payment_report(db: Session = Depends(get_db)):

    payments = db.query(Payment).all()

    return [
        {
            "payment_id": payment.id,
            "tenant_id": payment.tenant_id,
            "amount": payment.amount,
            "payment_date": payment.payment_date,
            "status": payment.status
        }
        for payment in payments
    ]