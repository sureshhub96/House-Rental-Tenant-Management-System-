from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.dependencies import (
    get_current_user,
    admin_or_owner
)
from app.models.user import User
from app.schemas.house import (
    HouseCreate,
    HouseUpdate,
    HouseResponse
)
from app.services.house_service import *

router = APIRouter(
    prefix="/houses",
    tags=["House Management"]
)


@router.post(
    "",
    response_model=HouseResponse
)
def create(
    house: HouseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return create_house(
        house,
        db,
        current_user
    )


@router.get(
    "",
    response_model=List[HouseResponse]
)
def get_all(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_houses(
        db,
        page,
        limit
    )


@router.get(
    "/{house_id}",
    response_model=HouseResponse
)
def get_one(
    house_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_house(
        house_id,
        db
    )


@router.put(
    "/{house_id}",
    response_model=HouseResponse
)
def update(
    house_id: int,
    house: HouseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return update_house(
        house_id,
        house,
        db,
        current_user
    )


@router.delete("/{house_id}")
def delete(
    house_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return delete_house(
        house_id,
        db,
        current_user
    )