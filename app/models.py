from datetime import datetime

CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Health", "Entertainment", "Salary", "Other"]

def expense_doc(title, amount, category, note, date_str):
    return {
        "title": title,
        "amount": float(amount),
        "category": category,
        "note": note,
        "date": datetime.strptime(date_str, "%Y-%m-%d"),
        "created_at": datetime.utcnow()
    }
