Contribution: NEHİR ZORGÜL (2409111026], @[nehirzorgul])
My part: config.py
I wrote config.py, the file that stores the shared settings for the Personal Expense System. It keeps the database name, budget limit, expense categories, and menu text in one place.
DB_NAME
Stores "expenses.db", the name of the SQLite database file where expense records are saved.
BUDGET_LIMIT
Stores the budget limit of 2,000 TL as a float (2000.0). The program compares total spending with this value to decide when to show a budget alert.
CATEGORIES
Uses a dictionary to match each choice to a category. "1" means "Food", "2" means "Transport", and "3" means "Other". The keys are strings because input() returns text. For example, CATEGORIES["2"] gives us "Transport".
MENU
Stores the main menu text with three options: Add expense, Show report, and Exit. I used triple quotes (""") to keep the whole menu in one string across several lines.
CATEGORY_MENU
Stores the category menu shown when the user adds an expense. It displays 1. Food, 2. Transport, and 3. Other. The program checks the user's choice using the CATEGORIES dictionary.
How my file connects to the others
- database.py uses DB_NAME to open the database file and CATEGORIES to fill the category table when it is empty.
- rules.py uses BUDGET_LIMIT to check whether total spending is over the budget.
- actions.py uses CATEGORY_MENU to show the options and CATEGORIES to check the user's choice.
- main.py uses MENU to display the main menu.
Course topics I used
Variables, strings, floats, dictionaries with keys and values, and multiline strings with triple quotes. I used uppercase names for shared settings so they are easy to recognize.
