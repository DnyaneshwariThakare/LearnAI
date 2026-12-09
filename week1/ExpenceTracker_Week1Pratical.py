import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    """Loads saved expenses from JSON file if it exists."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    """Saves the list of expenses to the JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    """Prompts for category and amount, validates input, and appends the item."""
    category = input("Enter category (e.g., Food, Transport): ").strip().capitalize()
    
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount must be positive. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

    # Store entry as a dictionary
    expenses.append({"category": category, "amount": amount})
    save_expenses(expenses)
    print(f"Added ₹{amount:.2f} under '{category}'.\n")

def list_expenses(expenses):
    """Displays all recorded expenses."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    
    print("\n--- Recorded Expenses ---")
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. {item['category']}: ₹{item['amount']:.2f}")
    print()

def show_total(expenses):
    """Calculates and displays total expenditure."""
    total = sum(item["amount"] for item in expenses)
    print(f"\nTotal Spending: ₹{total:.2f}\n")

def main():
    expenses = load_expenses()
    
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Show Total")
        print("4. Quit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.\n")

if __name__ == "__main__":
    main()