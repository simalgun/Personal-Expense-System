# Personal Expense System

A small command-line application that tracks personal spending. The user enters
expenses as **Food**, **Transport** or **Other**, and the program saves them in a
database, warns when the budget limit is passed, and prints a report that ends
with the **total spending**.

## The problem it solves

People often lose track of small daily expenses. This tool lets a user record each
expense in a few seconds, keeps the data between runs, and gives an immediate
warning when total spending goes over a personal budget.

## Features

- Add an expense by choosing a category and typing an amount
- Data is stored permanently in a SQLite database (`expenses.db`, created automatically)
- Business rule: if the total spending is above the budget limit, an **ALERT** is shown
  together with the user's next step; otherwise the remaining budget is shown
- Report: lists every saved expense with its category and adds the **TOTAL** as the last line
- Input validation: wrong menu choices, letters, empty text, zero, negative, `nan`,
  `inf` and huge amounts are rejected and nothing is saved

## How to run

Python 3.12 or newer is needed (the `autocommit` option of `sqlite3`).

```
python main.py
```

Example session:

```
=== Personal Expense System ===
1. Add expense
2. Show report
3. Exit
Choose: 1
1. Food
2. Transport
3. Other
Category: 2
Amount (TL): 2100
Saved!
ALERT: 2100.00 TL is over the limit!
Next step: choose 2 for the report.
```

The budget limit (2000 TL) can be changed in `config.py`.

## Project structure

```
.
├── main.py          # starts the program and shows the menu
├── config.py        # settings: database name, budget limit, categories, menu texts
├── database.py      # SQLite tables, categories and reading expenses with JOIN
├── rules.py         # input check, total calculation and the budget alert
├── actions.py       # what happens when the user chooses "add" or "report"
├── contributions/   # one file per team member
├── .gitignore       # keeps generated files (database, cache) out of the repo
└── README.md
```

Every Python file is at most 25 lines. All files are in one folder, so the
imports are simple (`from config import ...`).

## What each file does

| File | Purpose |
|---|---|
| `main.py` | Connects to the database, prints the menu in a `while` loop and sends choice 1 to `add_flow`, choice 2 to `report_flow`, and choice 3 ends the program. |
| `config.py` | Keeps the constants used by all files, so a setting is changed in one place only. |
| `database.py` | `connect()` opens `expenses.db`, turns on foreign keys, creates the `categories` and `expenses` tables and fills the categories on the first run. `get_expenses()` reads each expense with its category name using a `JOIN`. |
| `rules.py` | `read_amount()` checks the typed amount, `calculate_total()` adds all amounts with a loop, `check_budget()` is the business rule that returns an OK message or an ALERT. |
| `actions.py` | `add_flow()` asks for category and amount, validates them, saves the expense with `INSERT` and prints the budget check. `report_flow()` prints all expenses and the total. |

## Database design

Two tables are linked with a foreign key:

```
categories                  expenses
----------                  --------
id   (primary key)  <----   category_id (foreign key)
name                        id (primary key)
                            amount
```

Each expense record points to one category record. `get_expenses()` follows this
link with a `JOIN` to show "Food: 150.50 TL" instead of a number.
**SQLite** was chosen because this is a single-user, offline, personal tool: the
data lives in one local file and no server is needed.

## Course topics used

- Variables, `if/elif/else`, comparisons, `and` / `not` (Week 1)
- Lists, `for` loops, the accumulator pattern, file operations (Week 2)
- Functions, `input()`, `while` loops, imports and `if __name__ == "__main__"` (Week 3)
- SQLite: tables, `INSERT`, `SELECT`, `JOIN`, foreign keys, placeholders `?`,
  `executemany`, `fetchone` / `fetchall` and error handling with `try/except` (Weeks 9-10)

## Robustness

- Placeholders (`?`) are used in every SQL command with user data, so typed text can
  never change the SQL command.
- Foreign keys are enforced, so an expense cannot point to a category that does not exist.
- Invalid menu choices and invalid amounts never crash the program and never reach the database.

## Team

Melda Mermerkaya, Şimal Gün, Nehir Zorgül, İpek Öner, Azra Taş

See the `contributions/` folder for what each member did.
