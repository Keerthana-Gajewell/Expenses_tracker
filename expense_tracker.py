# Expense Tracker with CSV Storage

import csv
from datetime import datetime

FILENAME = "expenses.csv"

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILENAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, amount, category, description])

    print("Expense Added Successfully!")

def view_expenses():
    try:
        with open(FILENAME, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses found!")

def menu():
    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

menu()
