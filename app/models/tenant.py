from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.db import Base


class Tenant(Base):
    __tablename__ = "tenants"

    # primary key
    id = Column(Integer, primary_key=True, index=True)

    # user reference
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    # house reference
    house_id = Column(Integer, ForeignKey("houses.id", ondelete="CASCADE"), unique=True, nullable=False)

    # tenant details
    phone = Column(String(15), nullable=False)
    aadhaar_number = Column(String(12), unique=True, nullable=False)

    # agreement details
    move_in_date = Column(Date, nullable=False)
    agreement_end_date = Column(Date, nullable=False)

    # active tenant status
    is_active = Column(Boolean, default=True)

    # relationships
    user = relationship("User", back_populates="tenant")
    house = relationship("House", back_populates="tenant")
    payments = relationship("Payment", back_populates="tenant", cascade="all, delete-orphan")