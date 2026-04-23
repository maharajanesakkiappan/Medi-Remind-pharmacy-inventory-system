from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session
from .. import crud, models
from ..database import SessionLocal
from fpdf import FPDF
from datetime import date
import io

router = APIRouter(
    prefix="/reports",
    tags=["reports"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, 'Medi-Remind Report', border=False, align='C')
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

@router.get("/expiry")
def generate_expiry_report(db: Session = Depends(get_db)):
    # Fetch expired and expiring soon items
    inventory = db.query(models.Inventory).all()
    today = date.today()
    expired_items = []
    
    for item in inventory:
        if item.expiry_date < today:
            expired_items.append(item)

    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_font("helvetica", size=12)
    
    pdf.cell(0, 10, f"Expiry Report - Generated on {today}", ln=True, align='C')
    pdf.ln(10)
    
    if not expired_items:
        pdf.cell(0, 10, "No expired items found.", ln=True)
    else:
        # Table Header
        pdf.set_font("helvetica", 'B', 10)
        pdf.cell(20, 10, "Batch ID", border=1)
        pdf.cell(60, 10, "Medicine", border=1)
        pdf.cell(30, 10, "Expiry Date", border=1)
        pdf.cell(40, 10, "Supplier", border=1)
        pdf.cell(40, 10, "Contact", border=1)
        pdf.ln()
        
        # Table Body
        pdf.set_font("helvetica", size=10)
        for item in expired_items:
            medicine_name = item.medicine.brand_name if item.medicine else "Unknown"
            supplier_name = item.supplier.supplier_name if item.supplier else "Unknown"
            contact = item.supplier.contact_info if item.supplier else "N/A"
            
            pdf.cell(20, 10, str(item.batch_id), border=1)
            pdf.cell(60, 10, medicine_name[:25], border=1) # Truncate if too long
            pdf.cell(30, 10, str(item.expiry_date), border=1)
            pdf.cell(40, 10, supplier_name[:18], border=1)
            pdf.cell(40, 10, contact[:18], border=1)
            pdf.ln()

    # Output to bytes
    pdf_bytes = pdf.output(dest='S').encode('latin-1')
    
    return Response(content=pdf_bytes, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=expiry_report.pdf"})

@router.get("/inventory")
def generate_inventory_report(db: Session = Depends(get_db)):
    inventory = db.query(models.Inventory).all()
    today = date.today()

    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_font("helvetica", size=12)
    
    pdf.cell(0, 10, f"Inventory Status Report - Generated on {today}", ln=True, align='C')
    pdf.ln(10)
    
    if not inventory:
        pdf.cell(0, 10, "No inventory items found.", ln=True)
    else:
        # Table Header
        pdf.set_font("helvetica", 'B', 10)
        pdf.cell(20, 10, "Batch ID", border=1)
        pdf.cell(60, 10, "Medicine", border=1)
        pdf.cell(20, 10, "Qty", border=1)
        pdf.cell(30, 10, "Expiry", border=1)
        pdf.cell(30, 10, "Status", border=1)
        pdf.ln()
        
        # Table Body
        pdf.set_font("helvetica", size=10)
        for item in inventory:
            medicine_name = item.medicine.brand_name if item.medicine else "Unknown"
            
            status = "Safe"
            if item.expiry_date < today:
                status = "Expired"
            elif (item.expiry_date - today).days <= 30:
                status = "Expiring Soon"

            pdf.cell(20, 10, str(item.batch_id), border=1)
            pdf.cell(60, 10, medicine_name[:25], border=1)
            pdf.cell(20, 10, str(item.quantity), border=1)
            pdf.cell(30, 10, str(item.expiry_date), border=1)
            pdf.cell(30, 10, status, border=1)
            pdf.ln()

    # Output to bytes
    pdf_bytes = pdf.output(dest='S').encode('latin-1')
    
    return Response(content=pdf_bytes, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=inventory_report.pdf"})
