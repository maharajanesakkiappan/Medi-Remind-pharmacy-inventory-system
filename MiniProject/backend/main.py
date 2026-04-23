from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import medicines, suppliers, inventory, dashboard, advanced, reports
from .database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Medi-Remind API", description="Pharmacy Inventory and Expiry Tracking System")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(medicines.router)
app.include_router(suppliers.router)
app.include_router(inventory.router)
app.include_router(dashboard.router)
app.include_router(advanced.router)
app.include_router(reports.router)

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
def read_root():
    return FileResponse('frontend/index.html')
