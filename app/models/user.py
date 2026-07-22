from sqlalchemy import Column, Integer, String, Boolean, Enum
from sqlalchemy.orm import relationship
import enum

from app.db import Base


# user roles
class UserRole(str, enum.Enum):
    ADMIN = "Admin"
    OWNER = "Owner"
    TENANT = "Tenant"


class User(Base):
    __tablename__ = "users"

    # primary key
    id = Column(Integer, primary_key=True, index=True)

    # basic details
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)

    # role
    role = Column(Enum(UserRole), nullable=False)

    # account status
    is_active = Column(Boolean, default=True)

    # relationships
    houses = relationship("House", back_populates="owner", cascade="all, delete-orphan")
    tenant = relationship("Tenant", back_populates="user", uselist=False, cascade="all, delete-orphan")