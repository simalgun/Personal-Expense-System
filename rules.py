# rules.py - input check, total and budget alert
from config import BUDGET_LIMIT

def read_amount(text):
    try:
        amount = float(text.strip())
    except ValueError:
        return None
    if amount <= 0:
        return None
    return amount

def calculate_total(rows):
    total = 0
    for name, amount in rows:
        total = total + amount
    return total

def check_budget(total):
    if total > BUDGET_LIMIT:
        alert = f"ALERT: {total:.2f} TL is over the limit!"
        return alert + "\nNext step: choose 2 for the report."
    return f"OK: {BUDGET_LIMIT - total:.2f} TL left in budget."
