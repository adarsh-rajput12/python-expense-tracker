
import csv
import os

expenses = []


# Display menu
def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spending")
    print("4. Show Category-wise Spending")
    print("5. Save Expenses")
    print("6. Exit")


# Add a new expense
def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    category = input("Enter category (Food/Travel/Shopping): ")
    description = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n===== ALL EXPENSES =====")

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense {i}")
        print(f"Amount: ₹{expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")


# Calculate total spending
def total_spending():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Spending: ₹{total:.2f}")


# Category-wise spending
def category_spending():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print("\n===== CATEGORY-WISE SPENDING =====")

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")


# Save expenses to CSV
def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["amount", "category", "description"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved successfully!")


# Load previous expenses
def load_expenses():
    if os.path.exists("expenses.csv"):
        with open("expenses.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

        print("Previous expenses loaded successfully!")


# Main program
load_expenses()

while True:
    show_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        category_spending()

    elif choice == "5":
        save_expenses()

    elif choice == "6":
        save_expenses()
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
