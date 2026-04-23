from datetime import date, timedelta
from .. import models

def get_suggestions(batch: models.Inventory, medicine: models.Medicine):
    suggestions = []
    today = date.today()
    expiry_date = batch.expiry_date
    
    # Expiry Logic
    if expiry_date < today:
        suggestions.append({
            "action": "Dispose",
            "reason": "Medicine has expired.",
            "priority": "High",
            "supplier_name": batch.supplier.supplier_name if batch.supplier else "Unknown Supplier",
            "contact_info": batch.supplier.contact_info if batch.supplier else "N/A"
        })
        suggestions.append({
            "action": "Return to Supplier",
            "reason": "Check if supplier accepts returns for expired goods.",
            "priority": "Medium",
            "supplier_name": batch.supplier.supplier_name if batch.supplier else "Unknown Supplier",
            "contact_info": batch.supplier.contact_info if batch.supplier else "N/A"
        })
    elif expiry_date <= today + timedelta(days=30):
        suggestions.append({
            "action": "Discount Sale",
            "reason": "Expiring soon. Clear stock with limits.",
            "priority": "High"
        })
        suggestions.append({
            "action": "Transfer to another branch",
            "reason": "If demand is low here, move to high demand area.",
            "priority": "Medium"
        })
    
    # Stock Logic
    if batch.quantity < 10:
        suggestions.append({
            "action": "Reorder",
            "reason": "Stock is critically low.",
            "priority": "High"
        })

    return suggestions
