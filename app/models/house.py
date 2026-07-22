from sqlalchemy import Column, Integer, String, Float, Enum, ForeignKey
from sqlalchemy.orm import relationship
import enum

from app.db import Base


# house availability status
class HouseStatus(str, enum.Enum):
    AVAILABLE = "Available"
    OCCUPIED = "Occupied"
    UNDER_MAINTENANCE = "Under Maintenance"


class House(Base):
    __tablename__ = "houses"

    # primary key
    id = Column(Integer, primary_key=True, index=True)

    # house details
    house_name = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    rent_amount = Column(Float, nullable=False)
    house_type = Column(String(50), nullable=False)

    # availability status
    availability_status = Column(Enum(HouseStatus), nullable=False, default=HouseStatus.AVAILABLE)

    # owner reference
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    # relationships
    owner = relationship("User", back_populates="houses")
    tenant = relationship("Tenant", back_populates="house", uselist=False)