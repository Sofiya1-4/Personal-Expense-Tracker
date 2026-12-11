import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
FIELDNAMES = ["Expense ID", "Date", "Category", "Amount", "Description"]


def create_file():
    """Create the expense file with a header if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    """Read all expense records from the CSV file."""
    create_file()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses):
    """Save the supplied list of expenses to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)


def get_next_id(expenses):
    """Return the next available numeric expense ID."""
    ids = [int(item["Expense ID"]) for item in expenses if item["Expense ID"].isdigit()]
    return str(max(ids, default=0) + 1)


def get_valid_date(prompt, default_today=False):
    """Ask for a date in YYYY-MM-DD format."""
    while True:
        value = input(prompt).strip()
        if not value and default_today:
            return datetime.today().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Please enter the date in YYYY-MM-DD format (example: 2026-12-11).")


def get_valid_amount(prompt):
    """Ask for a positive expense amount."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount > 0:
                return round(amount, 2)
            print("Amount must be greater than zero.")
        except ValueError:
            print("Please enter a valid number, such as 250 or 250.50.")


def add_expense():
    expenses = load_expenses()
    expense_id = get_next_id(expenses)
    date = get_valid_date("Enter date (YYYY-MM-DD), or press Enter for today: ", True)
    category = input("Enter category (Food/Travel/Bills/Shopping/Other): ").strip().title()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip().title()
    amount = get_valid_amount("Enter amount: ")
    description = input("Enter description: ").strip()

    expenses.append({
        "Expense ID": expense_id,
        "Date": date,
        "Category": category,
        "Amount": f"{amount:.2f}",
        "Description": description
    })
    save_expenses(expenses)
    print(f"Expense added successfully! Expense ID: {expense_id}")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n" + "-" * 88)
    print(f"{'ID':<6}{'Date':<14}{'Category':<18}{'Amount':>12}  Description")
    print("-" * 88)
    for item in expenses:
        print(
            f"{item['Expense ID']:<6}"
            f"{item['Date']:<14}"
            f"{item['Category']:<18}"
            f"{float(item['Amount']):>12.2f}  "
            f"{item['Description']}"
        )
    print("-" * 88)


def view_expenses():
    display_expenses(load_expenses())


def search_expenses():
    expenses = load_expenses()
    category = input("Enter category to search: ").strip().casefold()
    matches = [item for item in expenses if item["Category"].casefold() == category]
    display_expenses(matches)


def update_expense():
    expenses = load_expenses()
    expense_id = input("Enter the Expense ID to update: ").strip()

    for item in expenses:
        if item["Expense ID"] == expense_id:
            print("Press Enter to keep the existing value.")
            new_date = input(f"Date [{item['Date']}] (YYYY-MM-DD): ").strip()
            if new_date:
                try:
                    item["Date"] = datetime.strptime(new_date, "%Y-%m-%d").strftime("%Y-%m-%d")
                except ValueError:
                    print("Invalid date. Update cancelled.")
                    return

            new_category = input(f"Category [{item['Category']}]: ").strip()
            new_amount = input(f"Amount [{item['Amount']}]: ").strip()
            new_description = input(f"Description [{item['Description']}]: ").strip()

            if new_amount:
                try:
                    amount = float(new_amount)
                    if amount <= 0:
                        raise ValueError
                    item["Amount"] = f"{amount:.2f}"
                except ValueError:
                    print("Invalid amount. Update cancelled.")
                    return

            if new_category:
                item["Category"] = new_category.title()
            if new_description:
                item["Description"] = new_description

            save_expenses(expenses)
            print("Expense updated successfully!")
            return

    print("Expense ID not found.")


def delete_expense():
    expenses = load_expenses()
    expense_id = input("Enter the Expense ID to delete: ").strip()
    remaining = [item for item in expenses if item["Expense ID"] != expense_id]

    if len(remaining) == len(expenses):
        print("Expense ID not found.")
        return

    save_expenses(remaining)
    print("Expense deleted successfully!")


def monthly_summary():
    expenses = load_expenses()
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Please enter the month in YYYY-MM format (example: 2026-12).")
        return

    selected = [item for item in expenses if item["Date"].startswith(month)]
    total = sum(float(item["Amount"]) for item in selected)

    print(f"\nMonthly summary for {month}")
    print(f"Number of expenses: {len(selected)}")
    print(f"Total spending: {total:.2f}")


def category_summary():
    expenses = load_expenses()
    totals = defaultdict(float)

    for item in expenses:
        totals[item["Category"]] += float(item["Amount"])

    if not totals:
        print("No expenses available for summary.")
        return

    print("\nSpending by category")
    print("-" * 35)
    for category, total in sorted(totals.items()):
        print(f"{category:<20} {total:>10.2f}")
    print("-" * 35)
    print(f"{'Total':<20} {sum(totals.values()):>10.2f}")


def main():
    create_file()

    while True:
        print("\n====================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("====================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expenses by Category")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Monthly Expense Summary")
        print("7. Category-wise Expense Summary")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            update_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            monthly_summary()
        elif choice == "7":
            category_summary()
        elif choice == "8":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 8.")


if __name__ == "__main__":
    main()
