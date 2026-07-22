from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.tenant import Tenant
from app.models.house import House
from app.models.user import User
from app.schemas.tenant import TenantCreate, TenantUpdate


def create_tenant(
    tenant: TenantCreate,
    db: Session,
    current_user: User
):

    # Email already exists
    email = db.query(Tenant).filter(
        Tenant.email == tenant.email
    ).first()

    if email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists."
        )

    # Aadhaar already exists
    aadhaar = db.query(Tenant).filter(
        Tenant.aadhaar_number == tenant.aadhaar_number
    ).first()

    if aadhaar:
        raise HTTPException(
            status_code=400,
            detail="Aadhaar number already exists."
        )

    # User already assigned
    existing_user = db.query(Tenant).filter(
        Tenant.user_id == tenant.user_id
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Tenant already assigned to a house."
        )

    # House exists
    house = db.query(House).filter(
        House.id == tenant.house_id
    ).first()

    if not house:
        raise HTTPException(
            status_code=404,
            detail="House not found."
        )

    # House already occupied
    if house.availability_status == "Occupied":
        raise HTTPException(
            status_code=400,
            detail="House already occupied."
        )

    new_tenant = Tenant(
        name=tenant.name,
        email=tenant.email,
        phone=tenant.phone,
        aadhaar_number=tenant.aadhaar_number,
        house_id=tenant.house_id,
        user_id=tenant.user_id,
        move_in_date=tenant.move_in_date,
        agreement_end_date=tenant.agreement_end_date
    )

    house.availability_status = "Occupied"

    db.add(new_tenant)
    db.commit()
    db.refresh(new_tenant)

    return new_tenant


def get_all_tenants(
    db: Session,
    page: int = 1,
    limit: int = 10
):

    skip = (page - 1) * limit

    tenants = (
        db.query(Tenant)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return tenants


def get_tenant(
    tenant_id: int,
    db: Session
):

    tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not tenant:
        raise HTTPException(
            status_code=404,
            detail="Tenant not found."
        )

    return tenant


def update_tenant(
    tenant_id: int,
    tenant: TenantUpdate,
    db: Session
):

    db_tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not db_tenant:
        raise HTTPException(
            status_code=404,
            detail="Tenant not found."
        )

    update_data = tenant.model_dump(exclude_unset=True)

    # House change
    if "house_id" in update_data:

        new_house = db.query(House).filter(
            House.id == update_data["house_id"]
        ).first()

        if not new_house:
            raise HTTPException(
                status_code=404,
                detail="House not found."
            )

        if (
            new_house.availability_status == "Occupied"
            and new_house.id != db_tenant.house_id
        ):
            raise HTTPException(
                status_code=400,
                detail="House already occupied."
            )

        old_house = db.query(House).filter(
            House.id == db_tenant.house_id
        ).first()

        if old_house:
            old_house.availability_status = "Available"

        new_house.availability_status = "Occupied"

    for key, value in update_data.items():
        setattr(db_tenant, key, value)

    db.commit()
    db.refresh(db_tenant)

    return db_tenant


def delete_tenant(
    tenant_id: int,
    db: Session
):

    tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not tenant:
        raise HTTPException(
            status_code=404,
            detail="Tenant not found."
        )

    house = db.query(House).filter(
        House.id == tenant.house_id
    ).first()

    if house:
        house.availability_status = "Available"

    db.delete(tenant)
    db.commit()

    return {
        "message": "Tenant deleted successfully."
    }