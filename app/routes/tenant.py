from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.tenant import (
    TenantCreate,
    TenantUpdate,
    TenantMessageResponse,
    TenantListResponse,
)
from app.schemas.common import MessageResponse
from app.services.tenant_service import (
    register_tenant_service,
    get_tenants_service,
    get_tenant_service,
    update_tenant_service,
    delete_tenant_service,
)
from app.utils.permissions import admin_or_owner_required

router = APIRouter(
    prefix="/tenants",
    tags=["Tenant Management"]
)


# register tenant
@router.post(
    "",
    response_model=TenantMessageResponse,
    status_code=201
)
def register_tenant(
    tenant_data: TenantCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return register_tenant_service(
        tenant_data,
        current_user,
        db
    )


# get all tenants
@router.get(
    "",
    response_model=TenantListResponse
)
def get_tenants(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_tenants_service(
        current_user,
        db
    )


# get tenant by id
@router.get(
    "/{tenant_id}",
    response_model=TenantMessageResponse
)
def get_tenant(
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_tenant_service(
        tenant_id,
        current_user,
        db
    )


# update tenant
@router.put(
    "/{tenant_id}",
    response_model=TenantMessageResponse
)
def update_tenant(
    tenant_id: int,
    tenant_data: TenantUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return update_tenant_service(
        tenant_id,
        tenant_data,
        current_user,
        db
    )


# delete tenant
@router.delete(
    "/{tenant_id}",
    response_model=MessageResponse
)
def delete_tenant(
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return delete_tenant_service(
        tenant_id,
        current_user,
        db
    )