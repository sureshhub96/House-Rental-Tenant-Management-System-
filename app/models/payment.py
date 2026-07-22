from sqlalchemy import Column, Integer, Float, String, Date, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    tenant_id = Column(Integer, ForeignKey("tenants.id"))

    payment_month = Column(String(20), nullable=False)

    amount = Column(Float, nullable=False)

    payment_date = Column(Date, nullable=False)

    payment_method = Column(String(50), nullable=False)

    payment_status = Column(String(20), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    tenant = relationship("Tenant", back_populates="payments")