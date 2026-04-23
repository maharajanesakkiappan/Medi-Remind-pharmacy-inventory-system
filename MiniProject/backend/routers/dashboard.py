from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud
from ..database import SessionLocal

router = APIRouter(
    prefix="/dashboard",
    tags=["dashboard"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):
    return crud.get_dashboard_stats(db)
