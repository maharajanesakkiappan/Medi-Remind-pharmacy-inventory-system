from typing import List, Optional
from pydantic import BaseModel
from datetime import date, datetime

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# User Schemas
class UserBase(BaseModel):
    username: str
    role: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True

# Supplier Schemas
class SupplierBase(BaseModel):
    supplier_name: str
    contact_info: Optional[str] = None

class SupplierCreate(SupplierBase):
    pass

class Supplier(SupplierBase):
    supplier_id: int

    class Config:
        orm_mode = True

# Medicine Schemas
class MedicineBase(BaseModel):
    brand_name: str
    generic_name: str
    category: str

class MedicineCreate(MedicineBase):
    pass

class Medicine(MedicineBase):
    med_id: int

    class Config:
        orm_mode = True

# Inventory/Batch Schemas
class InventoryBase(BaseModel):
    med_id: int
    supplier_id: int
    quantity: int
    expiry_date: date
    purchase_price: float

class InventoryCreate(InventoryBase):
    pass

class Inventory(InventoryBase):
    batch_id: int
    expiry_status: Optional[str] = None # Computed field: Red, Yellow, Green

    class Config:
        orm_mode = True

# Alert Schemas
class AlertBase(BaseModel):
    batch_id: int
    alert_type: str
    status: str

class AlertCreate(AlertBase):
    pass

class Alert(AlertBase):
    alert_id: int
    date_triggered: datetime

    class Config:
        orm_mode = True
