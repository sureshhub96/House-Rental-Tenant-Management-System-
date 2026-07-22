from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import (
    get_current_user,
    admin_or_owner
)
from app.models.user import User
from app.schemas.tenant import (
    TenantCreate,
    TenantUpdate,
    TenantResponse
)
from app.services.tenant_service import (
    create_tenant,
    get_all_tenants,
    get_tenant,
    update_tenant,
    delete_tenant
)

router = APIRouter(
    prefix="/tenants",
    tags=["Tenant Management"]
)


@router.post(
    "",
    response_model=TenantResponse
)
def create(
    tenant: TenantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return create_tenant(
        tenant,
        db,
        current_user
    )


@router.get(
    "",
    response_model=List[TenantResponse]
)
def get_all(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_tenants(
        db,
        page,
        limit
    )


@router.get(
    "/{tenant_id}",
    response_model=TenantResponse
)
def get_one(
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_tenant(
        tenant_id,
        db
    )


@router.put(
    "/{tenant_id}",
    response_model=TenantResponse
)
def update(
    tenant_id: int,
    tenant: TenantUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return update_tenant(
        tenant_id,
        tenant,
        db
    )


@router.delete("/{tenant_id}")
def delete(
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_or_owner)
):
    return delete_tenant(
        tenant_id,
        db
    )