# Contribution: Melda Mermerkaya (2409011042, @meldamermerkaya)

## My part: `actions.py`

I wrote `actions.py`, the file that handles adding expenses and displaying reports in the Personal Expense System. It contains two functions that connect user input, database operations, and budget rules.

### `add_flow(conn)`

Displays `CATEGORY_MENU` and asks the user to enter a category and an amount. It uses `strip()` to remove extra spaces from the category input and calls `read_amount()` to validate the amount. If the category is not in `CATEGORIES` or the amount is `None`, it prints an error message and saves nothing. Otherwise, it uses a parameterized SQL `INSERT` statement with `conn.execute()` to save the category ID and amount. It then retrieves the expenses, calculates the updated total, and displays the budget status using `check_budget()`.

### `report_flow(conn)`

Retrieves saved expenses using `get_expenses(conn)`. A `for` loop goes through each row and prints the category name and amount in TL. The amounts are formatted using f-strings and `:.2f` to display two decimal places. Finally, it calls `calculate_total(rows)` and prints the TOTAL at the end of the report.

## How my file connects to the others

- `config.py` provides `CATEGORY_MENU` and `CATEGORIES` for displaying and checking expense categories.
- `database.py` provides `get_expenses()` to retrieve saved expenses.
- `rules.py` provides `read_amount()`, `calculate_total()`, and `check_budget()` for input validation, total calculation, and budget control.

## Course topics I used

Functions and parameters, user input, `strip()`, `if/else` conditions with `not in` and `or`, `for` loops, tuple unpacking, type conversion with `int()`, f-strings, importing functions and constants from other files, and SQL database operations.

## My code: `actions.py`

```python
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
```
