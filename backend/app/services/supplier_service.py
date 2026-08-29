from sqlalchemy.orm import Session

from app.models.supplier import Supplier
from app.repositories.supplier_repository import (
    create as create_supplier_record,
    get_all as get_all_suppliers,
    get_by_id as get_supplier_by_id,
    update as update_supplier_record,
)
from app.schemas.supplier import SupplierCreate, SupplierUpdate


def create_supplier(
    db: Session,
    supplier_data: SupplierCreate,
) -> Supplier:
    supplier = Supplier(
        name=supplier_data.name,
        email=supplier_data.email,
        phone=supplier_data.phone,
        address=supplier_data.address,
    )

    return create_supplier_record(db, supplier)


def get_suppliers(
    db: Session,
) -> list[Supplier]:
    return get_all_suppliers(db)


def get_supplier(
    db: Session,
    supplier_id: int,
) -> Supplier | None:
    return get_supplier_by_id(db, supplier_id)


def update_supplier(
    db: Session,
    supplier: Supplier,
    update_data: SupplierUpdate,
) -> Supplier:
    changes = update_data.model_dump(
        exclude_unset=True,
    )

    if not changes:
        return supplier

    return update_supplier_record(
        db,
        supplier,
        changes,
    )