import json
import os
from datetime import datetime

EXPENSES_FILE = 'expenses.json'

def load_expenses():
    if not os.path.exists(EXPENSES_FILE):
        print(f"File {EXPENSES_FILE} not found. Creating a new one.")
        return {"expenses": []}
    try:
        with open(EXPENSES_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Error reading {EXPENSES_FILE}: {e}")
        return {"expenses": []}

def save_expenses(data):
    try:
        with open(EXPENSES_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        print(f"Error saving to {EXPENSES_FILE}: {e}")

def add_expense(category, amount, description, user, expense_type="General"):
    data = load_expenses()
    
    # Generate a simple incremental ID
    next_id = 1
    if data['expenses']:
        next_id = max(e['id'] for e in data['expenses']) + 1
    
    new_expense = {
        "id": next_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "category": category,
        "amount": float(amount),
        "description": description,
        "expense_type": expense_type,
        "user": user
    }
    
    data['expenses'].append(new_expense)
    save_expenses(data)
    print(f"Added expense: {description} (${amount})")
    return new_expense

if __name__ == "__main__":
    # Example usage for testing
    add_expense("Utilities", 100.0, "Electricity bill", "Fixed")
