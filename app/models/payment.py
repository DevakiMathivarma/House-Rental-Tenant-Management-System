from sqlalchemy import Column, Integer, Float, String, Date, Enum, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
import enum

from app.db import Base


# payment status
class PaymentStatus(str, enum.Enum):
    PENDING = "Pending"
    PAID = "Paid"
    OVERDUE = "Overdue"


class Payment(Base):
    __tablename__ = "payments"

    # unique payment for tenant and month
    __table_args__ = (
        UniqueConstraint("tenant_id", "payment_month", name="uq_tenant_payment_month"),
    )

    # primary key
    id = Column(Integer, primary_key=True, index=True)

    # tenant reference
    tenant_id = Column(Integer, ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False)

    # payment details
    payment_month = Column(String(20), nullable=False)
    amount = Column(Float, nullable=False)
    payment_date = Column(Date, nullable=False)
    payment_method = Column(String(50), nullable=False)

    # payment status
    payment_status = Column(Enum(PaymentStatus), nullable=False, default=PaymentStatus.PENDING)

    # relationship
    tenant = relationship("Tenant", back_populates="payments")