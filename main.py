print("\nAI Personal Finance Planner\n")

income = 50000

# Read transactions
with open("transactions.txt", "r") as file:
    transactions = file.readlines()

total_expense = 0

print("Monthly Expenses:\n")

for item in transactions:
    name, amount = item.strip().split(",")

    amount = int(amount)
    total_expense += amount

    print(f"{name}: ₹{amount}")

# Savings calculation
savings = income - total_expense

print("\n========== FINANCIAL SUMMARY ==========")
print(f"Monthly Income: ₹{income}")
print(f"Total Expenses: ₹{total_expense}")
print(f"Estimated Savings: ₹{savings}")

# Savings plan
goal = 200000
months = goal // savings if savings > 0 else 0

print(f"Months to reach ₹{goal}: {months}")

# Save report
with open("savings_plan.txt", "w") as file:
    file.write(f"Income: {income}\n")
    file.write(f"Expenses: {total_expense}\n")
    file.write(f"Savings: {savings}\n")

print("======================================")