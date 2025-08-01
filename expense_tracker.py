import json
import os
from datetime import datetime
import matplotlib.pyplot as plt

# File to store expense data
FILE_NAME = "expenses.json"

# ---------------- File Handling ---------------- #
def load_expenses():
    """Load expenses from JSON file if it exists."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    """Save expenses to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# ---------------- Core Functionalities ---------------- #
def add_expense(expenses):
    """Add a new expense."""
    try:
        amount = float(input("Enter expense amount: "))
        category = input("Enter category (Food, Transport, Entertainment, etc.): ")
        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")

        if date_input.strip() == "":
            date_input = datetime.now().strftime("%Y-%m-%d")

        expense = {"amount": amount, "category": category, "date": date_input}
        expenses.append(expense)
        save_expenses(expenses)
        print("✅ Expense added successfully!\n")
    except ValueError:
        print("❌ Invalid amount. Please enter a numeric value.\n")

def view_summary(expenses):
    """Display expense summaries by category, total, and per day."""
    if not expenses:
        print("No expenses found!\n")
        return

    total_spending = 0
    category_summary = {}

    for expense in expenses:
        total_spending += expense["amount"]
        category_summary[expense["category"]] = category_summary.get(expense["category"], 0) + expense["amount"]

    print("\n--- Expense Summary ---")
    print(f"Total Spending: ${total_spending:.2f}\n")
    print("Category-wise Spending:")
    for category, total in category_summary.items():
        print(f"  {category}: ${total:.2f}")

    # Daily spending summary
    daily_summary = {}
    for expense in expenses:
        date = expense["date"]
        daily_summary[date] = daily_summary.get(date, 0) + expense["amount"]

    print("\nDaily Spending:")
    for date, total in sorted(daily_summary.items()):
        print(f"  {date}: ${total:.2f}")
    print()

def delete_expense(expenses):
    """Delete an expense by index."""
    if not expenses:
        print("No expenses to delete!\n")
        return

    print("\n--- Delete Expense ---")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} | {expense['category']} | ${expense['amount']:.2f}")

    try:
        choice = int(input("Enter expense number to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"✅ Deleted expense: {removed['category']} - ${removed['amount']:.2f}\n")
        else:
            print("❌ Invalid selection.\n")
    except ValueError:
        print("❌ Invalid input.\n")

def edit_expense(expenses):
    """Edit an existing expense."""
    if not expenses:
        print("No expenses to edit!\n")
        return

    print("\n--- Edit Expense ---")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} | {expense['category']} | ${expense['amount']:.2f}")

    try:
        choice = int(input("Enter expense number to edit: "))
        if 1 <= choice <= len(expenses):
            expense = expenses[choice - 1]
            print("Leave field empty to keep old value.")

            new_amount = input(f"New amount (current: {expense['amount']}): ")
            new_category = input(f"New category (current: {expense['category']}): ")
            new_date = input(f"New date YYYY-MM-DD (current: {expense['date']}): ")

            if new_amount.strip():
                expense["amount"] = float(new_amount)
            if new_category.strip():
                expense["category"] = new_category
            if new_date.strip():
                expense["date"] = new_date

            save_expenses(expenses)
            print("✅ Expense updated successfully!\n")
        else:
            print("❌ Invalid selection.\n")
    except ValueError:
        print("❌ Invalid input.\n")

def show_graph(expenses):
    """Display a pie chart of category-wise spending using Matplotlib."""
    if not expenses:
        print("No expenses to visualize!\n")
        return

    category_summary = {}
    for expense in expenses:
        category_summary[expense["category"]] = category_summary.get(expense["category"], 0) + expense["amount"]

    categories = list(category_summary.keys())
    amounts = list(category_summary.values())

    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Expense Distribution by Category")
    plt.show()

# ---------------- Main Menu ---------------- #
def main():
    expenses = load_expenses()
    while True:
        print("=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Delete Expense")
        print("4. Edit Expense")
        print("5. Show Graphical Summary")
        print("6. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_summary(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            edit_expense(expenses)
        elif choice == "5":
            show_graph(expenses)
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
