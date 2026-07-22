from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.house import House
from app.schemas.house import HouseCreate, HouseUpdate
from app.models.user import User


def create_house(
    house: HouseCreate,
    db: Session,
    current_user: User
):

    if house.rent_amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Rent amount must be greater than 0."
        )

    new_house = House(
        house_name=house.house_name,
        address=house.address,
        rent_amount=house.rent_amount,
        house_type=house.house_type,
        availability_status=house.availability_status,
        owner_id=current_user.id
    )

    db.add(new_house)
    db.commit()
    db.refresh(new_house)

    return new_house


def get_all_houses(
    db: Session,
    page: int = 1,
    limit: int = 10
):

    skip = (page - 1) * limit

    houses = (
        db.query(House)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return houses


def get_house(
    house_id: int,
    db: Session
):

    house = db.query(House).filter(
        House.id == house_id
    ).first()

    if not house:
        raise HTTPException(
            status_code=404,
            detail="House not found."
        )

    return house


def update_house(
    house_id: int,
    house: HouseUpdate,
    db: Session,
    current_user: User
):

    db_house = db.query(House).filter(
        House.id == house_id
    ).first()

    if not db_house:
        raise HTTPException(
            status_code=404,
            detail="House not found."
        )

    if (
        current_user.role == "Owner"
        and db_house.owner_id != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="Not authorized."
        )

    update_data = house.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_house, key, value)

    db.commit()
    db.refresh(db_house)

    return db_house


def delete_house(
    house_id: int,
    db: Session,
    current_user: User
):

    house = db.query(House).filter(
        House.id == house_id
    ).first()

    if not house:
        raise HTTPException(
            status_code=404,
            detail="House not found."
        )

    if (
        current_user.role == "Owner"
        and house.owner_id != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="Not authorized."
        )

    db.delete(house)
    db.commit()

    return {
        "message": "House deleted successfully."
    }