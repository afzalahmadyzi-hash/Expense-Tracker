import csv
import os

filename = "expenses.csv"

# Create file if it doesn't exist
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Amount"])


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter Category (Food, Transport, Shopping): ")
        amount = input("Enter Amount: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([category, amount])

        print("Expense Added Successfully!")

    elif choice == "2":
        print("\n----- Expense List -----")

        with open(filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)

    elif choice == "3":
        total = 0

        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                total += float(row[1])

        print("Total Expense =", total)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")