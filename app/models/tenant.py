from sqlalchemy import Column, Integer, String, ForeignKey, Date, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(15), nullable=False)

    aadhaar_number = Column(String(12), unique=True, nullable=False)

    house_id = Column(Integer, ForeignKey("houses.id"), unique=True)

    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    move_in_date = Column(Date, nullable=False)

    agreement_end_date = Column(Date, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    house = relationship("House", back_populates="tenant")

    user = relationship("User", back_populates="tenant")

    payments = relationship(
        "Payment",
        back_populates="tenant",
        cascade="all, delete"
    )