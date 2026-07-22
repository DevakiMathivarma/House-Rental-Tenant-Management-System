from pydantic import BaseModel

from app.schemas.house import HouseResponse
from app.schemas.payment import PaymentResponse
from app.schemas.tenant import TenantResponse


# dashboard data
class DashboardReport(BaseModel):
    total_houses: int
    available_houses: int
    occupied_houses: int
    active_tenants: int
    inactive_tenants: int
    total_payments: int


# dashboard response
class DashboardReportResponse(BaseModel):
    message: str
    data: DashboardReport


# house report response
class HouseReportResponse(BaseModel):
    message: str
    data: list[HouseResponse]


# tenant report response
class TenantReportResponse(BaseModel):
    message: str
    data: list[TenantResponse]


# payment report response
class PaymentReportResponse(BaseModel):
    message: str
    data: list[PaymentResponse]