import json
import sys
import datetime
import random

# Mock database
MOCK_TRANSACTIONS = [
    {"id": "t1", "date": "2026-05-15", "amount": 1200.0, "category": "Gig Income", "description": "Freelance Design Project"},
    {"id": "t2", "date": "2026-05-20", "amount": -150.0, "category": "Utilities", "description": "Electric Bill"},
    {"id": "t3", "date": "2026-05-25", "amount": 800.0, "category": "Gig Income", "description": "Consulting Hours"},
    {"id": "t4", "date": "2026-06-01", "amount": -1200.0, "category": "Housing", "description": "Rent"},
    {"id": "t5", "date": "2026-06-05", "amount": -300.0, "category": "Groceries", "description": "Supermarket"},
    {"id": "t6", "date": "2026-06-10", "amount": 500.0, "category": "Gig Income", "description": "Ride-share driving"},
]

def handle_get_transactions(args):
    """Returns the mock transaction history."""
    return {"status": "success", "data": MOCK_TRANSACTIONS}

def handle_predict_cashflow(args):
    """Predicts future cashflow based on historical data and expected hours."""
    expected_hours = args.get("expected_hours", 20)
    hourly_rate = 40.0 # Mock average rate
    
    projected_income = expected_hours * hourly_rate
    fixed_expenses = 1350.0 # Mock fixed expenses based on history (Rent + Utilities)
    variable_expenses = 500.0 # Mock variable expenses
    
    projected_net = projected_income - fixed_expenses - variable_expenses
    
    forecast = []
    current_date = datetime.date.today()
    for i in range(4): # 4 weeks forecast
        forecast_date = current_date + datetime.timedelta(weeks=i+1)
        # Adding some randomness
        weekly_income = (projected_income / 4) * random.uniform(0.8, 1.2)
        weekly_expense = ((fixed_expenses + variable_expenses) / 4) * random.uniform(0.9, 1.1)
        forecast.append({
            "week": forecast_date.isoformat(),
            "projected_income": round(weekly_income, 2),
            "projected_expense": round(weekly_expense, 2),
            "projected_net": round(weekly_income - weekly_expense, 2)
        })
        
    return {
        "status": "success", 
        "summary": {
            "expected_monthly_income": projected_income,
            "projected_net": projected_net
        },
        "forecast": forecast
    }

def main():
    """Simple MCP-like loop over stdin/stdout."""
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            method = req.get("method")
            params = req.get("params", {})
            
            if method == "get_transactions":
                res = handle_get_transactions(params)
            elif method == "predict_cashflow":
                res = handle_predict_cashflow(params)
            else:
                res = {"status": "error", "message": f"Unknown method: {method}"}
                
            print(json.dumps({"id": req.get("id"), "result": res}))
            sys.stdout.flush()
        except Exception as e:
            print(json.dumps({"status": "error", "message": str(e)}))
            sys.stdout.flush()

if __name__ == "__main__":
    main()
