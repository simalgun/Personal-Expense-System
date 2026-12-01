# Contribution: ŞİMAL GÜN (2409111035, @simalgun)

## My part: `rules.py`

I wrote `rules.py`, the file that contains the rules of the Personal Expense System.
It has three functions and no database code, so it can be understood on its own.

### `read_amount(text)`
Turns the text typed by the user into a number. It uses `strip()` to remove spaces and
`float()` to convert the text. A `try/except ValueError` block catches letters or empty
text, so the program does not crash. The function returns `None` if the amount is not
greater than 0 or is bigger than 1,000,000. Writing the check as
`not (amount > 0 and amount <= 1000000)` also rejects `nan` and `inf`, because every
comparison with `nan` is false.

### `calculate_total(rows)`
Uses the accumulator pattern from Week 2: `total` starts at 0, a `for` loop adds each
amount, and the final total is returned. It is used both for the TOTAL line of the
report and for the budget check.

### `check_budget(total)`
This is the business rule of the project. If `total > BUDGET_LIMIT` it returns an
ALERT message followed by the next step ("choose 2 for the report"). Otherwise it
returns an OK message with the remaining budget. The messages are built with f-strings
and `:.2f` so money always has two decimals.

## How my file connects to the others

- `config.py` gives me `BUDGET_LIMIT`.
- `database.py` provides the list of `(category, amount)` rows that I add up.
- `actions.py` calls my three functions: `read_amount` before saving an expense, then
  `calculate_total` and `check_budget` right after saving, and `calculate_total` again
  for the TOTAL line of the report.

## Course topics I used

Functions and `return` values, `if` conditions with `and` / `not`, `for` loops and the
accumulator pattern, f-strings, `try/except` error handling, and importing a constant
from another file.
