from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Date, Float, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String) # Admin, Pharmacist, Viewer
    is_active = Column(Boolean, default=True)

class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True, index=True)
    supplier_name = Column(String, index=True)
    contact_info = Column(String)

    batches = relationship("Inventory", back_populates="supplier")

class Medicine(Base):
    __tablename__ = "medicines"

    med_id = Column(Integer, primary_key=True, index=True)
    brand_name = Column(String, index=True)
    generic_name = Column(String, index=True)
    category = Column(String)

    batches = relationship("Inventory", back_populates="medicine")

class Inventory(Base):
    __tablename__ = "inventory"

    batch_id = Column(Integer, primary_key=True, index=True)
    med_id = Column(Integer, ForeignKey("medicines.med_id"))
    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"))
    quantity = Column(Integer)
    expiry_date = Column(Date)
    purchase_price = Column(Float)
    
    medicine = relationship("Medicine", back_populates="batches")
    supplier = relationship("Supplier", back_populates="batches")
    alerts = relationship("Alert", back_populates="batch")

class Alert(Base):
    __tablename__ = "alerts"

    alert_id = Column(Integer, primary_key=True, index=True)
    batch_id = Column(Integer, ForeignKey("inventory.batch_id"))
    alert_type = Column(String) # Expired, Expiring Soon, Low Stock
    date_triggered = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="Active") # Active, Resolved

    batch = relationship("Inventory", back_populates="alerts")
