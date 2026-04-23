from sqlalchemy.orm import Session
from . import models, schemas
from .logic.expiry import calculate_expiry_status
from datetime import date, timedelta

# Medicines
def get_medicine(db: Session, med_id: int):
    return db.query(models.Medicine).filter(models.Medicine.med_id == med_id).first()

def get_medicines(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Medicine).offset(skip).limit(limit).all()

def create_medicine(db: Session, medicine: schemas.MedicineCreate):
    db_medicine = models.Medicine(**medicine.dict())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine

# Suppliers
def get_supplier(db: Session, supplier_id: int):
    return db.query(models.Supplier).filter(models.Supplier.supplier_id == supplier_id).first()

def get_suppliers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Supplier).offset(skip).limit(limit).all()

def create_supplier(db: Session, supplier: schemas.SupplierCreate):
    db_supplier = models.Supplier(**supplier.dict())
    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)
    return db_supplier

# Inventory (Batches)
def get_inventory(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Inventory).offset(skip).limit(limit).all()

def get_inventory_by_medicine(db: Session, med_id: int):
    return db.query(models.Inventory).filter(models.Inventory.med_id == med_id).all()

def create_inventory_item(db: Session, item: schemas.InventoryCreate):
    db_item = models.Inventory(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    # Check for alerts upon creation
    status = calculate_expiry_status(db_item.expiry_date)
    if status == "Red":
        create_alert(db, schemas.AlertCreate(batch_id=db_item.batch_id, alert_type="Expired", status="Active"))
    elif status == "Yellow":
        create_alert(db, schemas.AlertCreate(batch_id=db_item.batch_id, alert_type="Expiring Soon", status="Active"))
        
    return db_item

def create_alert(db: Session, alert: schemas.AlertCreate):
    db_alert = models.Alert(**alert.dict())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert

def get_alerts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Alert).offset(skip).limit(limit).all()

def get_dashboard_stats(db: Session):
    total_medicines = db.query(models.Medicine).count()
    inventory = db.query(models.Inventory).all()
    
    expired = 0
    expiring_soon = 0
    safe = 0
    
    for item in inventory:
        status = calculate_expiry_status(item.expiry_date)
        if status == "Red":
            expired += 1
        elif status == "Yellow":
            expiring_soon += 1
        else:
            safe += 1
            
    return {
        "total_medicines": total_medicines,
        "expired_stock": expired,
        "expiring_soon": expiring_soon,
        "safe_medicines": safe
    }
