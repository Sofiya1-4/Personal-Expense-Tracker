# Personal Expense Tracker

A beginner-friendly command-line application built with Python. It helps a user record, view, search, update and delete expenses, and review monthly and category-wise spending summaries.

## Features
- Add expenses with date, category, amount and description
- View all saved expenses
- Search expenses by category
- Update or delete an expense using its ID
- Calculate monthly spending totals
- Calculate category-wise spending totals
- Save records in a CSV file so they remain available between runs

## Requirements
- Python 3
- No third-party packages are required. The project uses Python standard-library modules.

## How to Run the Project Using Visual Studio Code (VS Code) 

- Download the expense_tracker.py file.

- Open Visual Studio Code.

- Open the folder containing the Python file.

- Open expense_tracker.py.

- Make sure Python is installed.

- Open the VS Code terminal.

- Run the following command:
`python expense_tracker.py`
- The expense tracker menu will appear in the terminal.

- Enter the menu option to add, view, update, delete, or summarize expenses



## Run from a terminal
```bash
python expense_tracker.py
```

## CSV data format
The application creates `expenses.csv` with these columns:
`Expense ID, Date, Category, Amount, Description`

## Notes
- Enter dates as `YYYY-MM-DD`.
- Press Enter at the date prompt when adding an expense to use today's date.
- Expense amounts must be positive numbers.
- This is a local, single-user learning project; it is not a banking or payment application.
