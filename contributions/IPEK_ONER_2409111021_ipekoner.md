# Contribution: İpek Öner (2409111021, @ipekonerr)

## My part: `database.py`

I worked on `database.py`, which handles the application's SQLite database. It creates the required tables, connects the rest of the program to the database, adds the default expense categories when needed, and retrieves expenses together with their category names.

## What my file does

1. **Imports the required tools and settings.** `sqlite3` provides SQLite database access. `DB_NAME` and `CATEGORIES` are imported from `config.py`, so the database filename and category list are defined in one place.
2. **Opens a database connection.** `connect()` opens the database named by `DB_NAME` and returns the connection for other parts of the application to use.
3. **Enables foreign-key checks.** The `PRAGMA foreign_keys = ON` statement tells SQLite to enforce the relationship between expenses and categories.
4. **Creates the tables if needed.** The `categories` table stores category IDs and names. The `expenses` table stores each expense's ID, category ID, and amount. `CREATE TABLE IF NOT EXISTS` keeps existing tables intact.
5. **Adds the initial categories.** If the categories table is empty, `executemany()` inserts the ID/name pairs from `CATEGORIES`. This prevents the default categories from being inserted again on every connection.
6. **Returns the connection.** The caller can use the returned connection to add or query expense data.
7. **Retrieves expenses with category names.** `get_expenses(conn)` joins `expenses` with `categories` using `category_id` and returns rows containing the category name and amount.

## Why this file is separate

Keeping database setup and queries in one module avoids repeating SQL in the rest of the program. The other modules can call `connect()` when they need a database connection and `get_expenses(conn)` when they need expense data. The table definitions and category relationship are also maintained in one place.

## How my file connects to the others

- `database.py` imports `DB_NAME` and `CATEGORIES` from `config.py`.
- `connect()` provides a SQLite connection that application code can use to save or read records.
- `get_expenses(conn)` gives the calling code expense amounts alongside readable category names.
- The `expenses.category_id` foreign key links each expense to a row in `categories`.

## Course topics I used

Python modules and imports, functions, SQLite connections, SQL table creation, primary keys, foreign keys, conditional checks, parameterized SQL, `executemany()`, and `JOIN` queries.
