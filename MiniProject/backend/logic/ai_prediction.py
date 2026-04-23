import random
from datetime import date, timedelta

def predict_demand(med_id: int):
    # Mock AI prediction
    # In a real app, this would use historical sales data and scikit-learn
    
    predicted_demand = random.randint(10, 100)
    confidence = random.uniform(0.7, 0.95)
    
    return {
        "med_id": med_id,
        "predicted_monthly_demand": predicted_demand,
        "confidence_score": round(confidence, 2),
        "recommendation": "Increase Stock" if predicted_demand > 50 else "Maintain Stock"
    }

def predict_expiry_risk(batch_id: int, current_stock: int, expiry_date: date):
    # Predict if stock will expire before being sold
    days_to_expiry = (expiry_date - date.today()).days
    avg_daily_sales = random.uniform(0.5, 5.0) # Mock
    
    days_to_sell_out = current_stock / avg_daily_sales
    
    risk = "High" if days_to_sell_out > days_to_expiry else "Low"
    
    return {
        "batch_id": batch_id,
        "days_to_expiry": days_to_expiry,
        "estimated_days_to_sell_out": int(days_to_sell_out),
        "expiry_risk": risk
    }
