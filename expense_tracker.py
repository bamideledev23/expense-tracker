"""
A simple command-line expense tracker.

Features:
  - Add, view, filter, and total expenses
  - Save to and load from CSV
  - Monthly summaries and category reports
  - Text-based table output

Run in a terminal (Windows PowerShell, CMD, bash, etc.).
"""

import csv
import datetime
import os
from collections import defaultdict

# internal list to store expense records, each record is a dict
expenses = []


def clear_screen():
    """Clear the terminal screen for better readability."""
    os.system('cls' if os.name == 'nt' else 'clear')


def parse_date(date_str):
    """Parse a string into a date object. Raises ValueError on failure."""
    return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()


def add_expense():
    """Prompt the user for expense details and add to the list."""
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Category: ").strip()
    description = input("Description: ").strip()
    date_input = input("Date (YYYY-MM-DD) [today]: ").strip()
    if not date_input:
        date = datetime.date.today()
    else:
        try:
            date = parse_date(date_input)
        except ValueError:
            print("Bad date format, expected YYYY-MM-DD.")
            return

    record = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date,
    }
    expenses.append(record)
    print("Expense added.")


def view_expenses(records=None):
    """Display a list of expense records in tabular form."""
    if records is None:
        records = expenses

    if not records:
        print("No expenses to show.")
        return

    print(f"{'Date':<12} {'Amount':>10} {'Category':<15} {'Description'}")
    print("-" * 60)
    for rec in records:
        print(f"{rec['date']} {rec['amount']:10.2f} {rec['category']:<15} {rec['description']}")


def view_total(records=None):
    """Print the total amount of the given records (all if None)."""
    if records is None:
        records = expenses
    total = sum(rec['amount'] for rec in records)
    print(f"Total: ${total:.2f}")


def filter_by_category():
    """Ask for a category and display expenses in that category."""
    cat = input("Category to filter by: ").strip()
    filtered = [r for r in expenses if r['category'].lower() == cat.lower()]
    view_expenses(filtered)
    view_total(filtered)


def save_to_csv():
    """Write current expenses to a CSV file specified by the user."""
    filename = input("Filename to save (default expenses.csv): ").strip() or "expenses.csv"
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["amount", "category", "description", "date"])
            for r in expenses:
                writer.writerow([r['amount'], r['category'], r['description'], r['date'].isoformat()])
        print(f"Saved {len(expenses)} expenses to {filename}.")
    except IOError as e:
        print(f"Error writing file: {e}")


def load_from_csv():
    """Load expenses from a CSV file, replacing current list."""
    filename = input("Filename to load (default expenses.csv): ").strip() or "expenses.csv"
    try:
        with open(filename, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            loaded = []
            for row in reader:
                try:
                    amt = float(row['amount'])
                    dt = parse_date(row['date'])
                except (ValueError, KeyError):
                    print(f"Skipping bad row: {row}")
                    continue
                loaded.append({
                    "amount": amt,
                    "category": row.get('category', ''),
                    "description": row.get('description', ''),
                    "date": dt,
                })
        global expenses
        expenses = loaded
        print(f"Loaded {len(expenses)} expenses from {filename}.")
    except FileNotFoundError:
        print("File not found.")
    except IOError as e:
        print(f"Error reading file: {e}")


def monthly_summary():
    """Group expenses by year-month and display sums."""
    if not expenses:
        print("No expenses to summarize.")
        return
    by_month = defaultdict(float)
    for r in expenses:
        key = r['date'].strftime("%Y-%m")
        by_month[key] += r['amount']

    print("Month      Total")
    print("-------------------")
    for m, tot in sorted(by_month.items()):
        print(f"{m}   ${tot:.2f}")


def expenses_by_category():
    """Show total spending per category."""
    if not expenses:
        print("No expenses recorded.")
        return
    by_cat = defaultdict(float)
    for r in expenses:
        by_cat[r['category']] += r['amount']
    print(f"{'Category':<15} {'Total':>10}")
    print("-" * 26)
    for cat, tot in sorted(by_cat.items()):
        print(f"{cat:<15} ${tot:10.2f}")


def print_menu():
    """Display the main menu options."""
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Filter by Category")
    print("5. Save to CSV")
    print("6. Load from CSV")
    print("7. Exit")
    # extras
    print("8. Monthly Summary")
    print("9. Expense per Category")


def main():
    """Main loop prompting user until exit."""
    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_total()
        elif choice == '4':
            filter_by_category()
        elif choice == '5':
            save_to_csv()
        elif choice == '6':
            load_from_csv()
        elif choice == '7':
            print("Goodbye.")
            break
        elif choice == '8':
            monthly_summary()
        elif choice == '9':
            expenses_by_category()
        else:
            print("Invalid choice, please enter a number from 1 to 9.")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting gracefully.")
