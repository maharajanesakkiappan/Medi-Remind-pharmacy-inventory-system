from datetime import date, timedelta

def calculate_expiry_status(expiry_date: date) -> str:
    """
    Determines the expiry status (color code) for a given expiry date.
    
    Rules:
    - Red: Expired (expiry_date < today)
    - Yellow: Expiring soon (expiry_date within 30 days)
    - Green: Safe
    """
    today = date.today()
    
    if expiry_date < today:
        return "Red"
    elif expiry_date <= today + timedelta(days=30):
        return "Yellow"
    else:
        return "Green"
