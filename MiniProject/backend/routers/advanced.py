from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, models
from ..database import SessionLocal
from ..logic import decision_support, ai_prediction

router = APIRouter(
    prefix="/advanced",
    tags=["advanced"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/suggestions/{batch_id}")
def get_decision_suggestions(batch_id: int, db: Session = Depends(get_db)):
    batch = db.query(models.Inventory).filter(models.Inventory.batch_id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    
    medicine = db.query(models.Medicine).filter(models.Medicine.med_id == batch.med_id).first()
    suggestions = decision_support.get_suggestions(batch, medicine)
    return suggestions

@router.get("/predict/demand/{med_id}")
def get_demand_prediction(med_id: int):
    return ai_prediction.predict_demand(med_id)

@router.get("/predict/expiry-risk/{batch_id}")
def get_expiry_risk_prediction(batch_id: int, db: Session = Depends(get_db)):
    batch = db.query(models.Inventory).filter(models.Inventory.batch_id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
        
    return ai_prediction.predict_expiry_risk(batch.batch_id, batch.quantity, batch.expiry_date)
