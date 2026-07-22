from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class HouseCreate(BaseModel):
    house_name: str
    address: str
    rent_amount: float = Field(gt=0)
    house_type: str
    availability_status: str = "Available"


class HouseUpdate(BaseModel):
    house_name: str | None = None
    address: str | None = None
    rent_amount: float | None = Field(default=None, gt=0)
    house_type: str | None = None
    availability_status: str | None = None


class HouseResponse(BaseModel):
    id: int
    house_name: str
    address: str
    rent_amount: float
    house_type: str
    availability_status: str
    owner_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)