# Contribution: YOUR NAME (2409111026, @nehirzorgul)

## My part: `config.py`

I wrote `config.py`, the settings file of the Personal Expense System. It contains
only values and no logic, so every other file reads its settings from one place.

### What it contains
- `DB_NAME = "expenses.db"`: the name of the SQLite database file.
- `BUDGET_LIMIT = 2000.0`: the spending limit used by the budget alert.
  It is a float because money can have decimals.
- `CATEGORIES = {"1": "Food", "2": "Transport", "3": "Other"}`: a dictionary that
  connects the number typed by the user to the category name.
- `MENU` and `CATEGORY_MENU`: the texts of the main menu and the category menu,
  written as multi-line strings so the screens look the same everywhere.

### Why a separate file
A setting is changed in one place only. For example, if the budget limit changes
from 2000 to 3000, only one line in `config.py` has to be edited and the alert rule
in `rules.py` uses the new value automatically. Constants are written in
UPPER_CASE so they are easy to recognize in the other files.

## How my file connects to the others

- `database.py` imports `DB_NAME` to open the database and `CATEGORIES` to fill the
  `categories` table on the first run.
- `rules.py` imports `BUDGET_LIMIT` for the business rule in `check_budget`.
- `actions.py` imports `CATEGORY_MENU` to show the categories and `CATEGORIES` to
  check that the typed choice is valid.
- `main.py` imports `MENU` to print the main menu.

## Course topics I used

Variables and data types (`str`, `float`), dictionaries, multi-line strings, naming
constants, and importing values from another file with `from config import ...`.
