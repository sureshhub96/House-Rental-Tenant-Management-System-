from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class House(Base):
    __tablename__ = "houses"

    id = Column(Integer, primary_key=True, index=True)

    house_name = Column(String(100), nullable=False)

    address = Column(String(255), nullable=False)

    rent_amount = Column(Float, nullable=False)

    house_type = Column(String(50), nullable=False)

    availability_status = Column(String(50), default="Available")

    owner_id = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    owner = relationship("User", back_populates="houses")

    tenant = relationship("Tenant", back_populates="house", uselist=False)