from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas
from ..database import SessionLocal
from ..logic.expiry import calculate_expiry_status

router = APIRouter(
    prefix="/inventory",
    tags=["inventory"],
    responses={404: {"description": "Not found"}},
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Inventory)
def create_inventory_item(item: schemas.InventoryCreate, db: Session = Depends(get_db)):
    return crud.create_inventory_item(db=db, item=item)

@router.get("/", response_model=List[schemas.Inventory])
def read_inventory(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    inventory = crud.get_inventory(db, skip=skip, limit=limit)
    # Enrich with computed status
    for item in inventory:
        item.expiry_status = calculate_expiry_status(item.expiry_date)
    return inventory
