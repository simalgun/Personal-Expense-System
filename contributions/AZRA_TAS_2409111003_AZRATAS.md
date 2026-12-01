# Contribution: Azra Taş (2409111003, @azrataas)

## My part: `main.py`

I wrote `main.py`, the entry point and main menu loop of the Personal Expense System. It connects all modules together, manages the database session lifecycle, and routes the user's menu choices to the appropriate workflows.

### What it contains
- `main()` function: controls the overall execution flow of the application from startup to exit.
- Database lifecycle management: opens the SQLite connection once at startup with `conn = connect()` and safely closes it before exiting with `conn.close()`.
- Menu loop (`while True`): repeatedly prints `MENU` and reads the user's selection using `input("Choose: ").strip()` so accidental leading or trailing spaces do not cause invalid inputs.
- Menu routing (`if / elif / else`):
  - `"1"` calls `add_flow(conn)` to record a new expense.
  - `"2"` calls `report_flow(conn)` to view the spending report.
  - `"3"` uses `break` to exit the loop, closes the database connection, and prints `"Goodbye!"`.
  - Any other input prints `"Please choose 1, 2 or 3."` and prompts the user again.
- Entry-point guard (`if __name__ == "__main__": main()`): ensures `main()` runs automatically only when `main.py` is executed directly, rather than when imported by another module.

### Why a separate file
Separating the main control loop into `main.py` keeps user navigation and program flow independent from database queries, business rules, and configuration settings. If a new menu option is added later, only `MENU` in `config.py` and a single `elif` branch in `main.py` need to be updated without touching the underlying logic. In addition, opening `conn` once in `main()` and passing it to the action functions avoids repeatedly opening and closing the database on every menu choice.

## How my file connects to the others

- `config.py`: `main.py` imports `MENU` to display the main menu text consistently on every iteration of the loop.
- `database.py`: `main.py` imports `connect` to open the database connection (`conn`) at startup and closes it cleanly on exit.
- `actions.py`: `main.py` imports `add_flow` and `report_flow`, passing the active `conn` object to whichever operation the user selects.

## Course topics I used

Functions (`def main():`), `while True` loops and `break`, conditional statements (`if / elif / else`), user input and string methods (`input().strip()`), modular imports (`from ... import ...`), passing connection objects as function arguments, and the `if __name__ == "__main__":` entry-point guard.
