
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Expense", "Category", "Amount"])


# Add a new expense
def add_expense():
    print("\n--- Add Expense ---")

    expense = input("Enter expense name: ").strip()
    if not expense:
        print("Expense name cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Enter category (Food/Travel/Shopping/Other): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    date_input = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        date = datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            date.strftime("%Y-%m-%d"),
            expense,
            category,
            f"{amount:.2f}"
        ])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 65)
    print(f"{'Date':<15}{'Expense':<18}{'Category':<15}{'Amount':>10}")
    print("-" * 65)

    for item in expenses:
        print(
            f"{item['Date']:<15}"
            f"{item['Expense']:<18}"
            f"{item['Category']:<15}"
            f"Rs. {float(item['Amount']):.2f}"
        )

    print("-" * 65)


# Show category-wise totals
def category_total():
    print("\n--- Category-wise Total ---")

    totals = defaultdict(float)

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for item in reader:
            totals[item["Category"]] += float(item["Amount"])

    if not totals:
        print("No expenses found.")
        return

    for category, total in sorted(totals.items()):
        print(f"{category}: Rs. {total:.2f}")


# Show monthly total
def monthly_total():
    print("\n--- Monthly Expense Total ---")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return

    total = 0.0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for item in reader:
            if item["Date"].startswith(month):
                total += float(item["Amount"])

    print(f"Total expenses for {month}: Rs. {total:.2f}")


# Main menu
def main():
    create_file()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category-wise Total")
        print("4. Monthly Total")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_total()

        elif choice == "4":
            monthly_total()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
