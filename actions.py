# actions.py - what happens for each menu choice
from config import CATEGORY_MENU, CATEGORIES
from database import get_expenses
from rules import read_amount, calculate_total, check_budget


def add_flow(conn):
    print(CATEGORY_MENU)
    choice = input("Category: ").strip()
    amount = read_amount(input("Amount (TL): "))
    if choice not in CATEGORIES or amount is None:
        print("Invalid input, nothing saved.")
    else:
        sql = """INSERT INTO expenses(category_id, amount)
        VALUES (?, ?)"""
        conn.execute(sql, (int(choice), amount))
        total = calculate_total(get_expenses(conn))
        print("Saved!")
        print(check_budget(total))


def report_flow(conn):
    rows = get_expenses(conn)
    print("--- Expense Report ---")
    for name, amount in rows:
        print(f"{name}: {amount:.2f} TL")
    print(f"TOTAL: {calculate_total(rows):.2f} TL")
