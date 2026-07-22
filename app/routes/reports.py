from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.report import (
    DashboardReportResponse,
    HouseReportResponse,
    TenantReportResponse,
    PaymentReportResponse,
)
from app.services.report_service import (
    get_dashboard_report_service,
    get_house_report_service,
    get_tenant_report_service,
    get_payment_report_service,
)
from app.utils.permissions import admin_or_owner_required

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# dashboard report
@router.get(
    "/dashboard",
    response_model=DashboardReportResponse
)
def get_dashboard_report(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_dashboard_report_service(current_user, db)


# house report
@router.get(
    "/houses",
    response_model=HouseReportResponse
)
def get_house_report(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_house_report_service(current_user, db)


# tenant report
@router.get(
    "/tenants",
    response_model=TenantReportResponse
)
def get_tenant_report(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_tenant_report_service(current_user, db)


# payment report
@router.get(
    "/payments",
    response_model=PaymentReportResponse
)
def get_payment_report(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_payment_report_service(current_user, db)