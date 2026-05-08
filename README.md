# AI Finance Planner

AI Finance Planner is a Python-based personal finance management project that analyzes spending patterns, calculates savings, and helps users simulate financial goals.

The project demonstrates basic AI-style financial analysis using transaction data and simple budgeting logic.

---

# Features

* Expense tracking
* Spending analysis
* Savings calculation
* Financial goal simulation
* Monthly financial summary
* Beginner-friendly Python project
* Lightweight and easy to understand

---

# Project Structure

```bash id="a6v3yp"
ai-finance-planner/
│
├── main.py
├── transactions.txt
├── savings_plan.txt
├── requirements.txt
└── README.md
```

---

# Technologies Used

* Python
* File Handling
* Financial Calculations
* Text Processing

---

# Installation

Install required dependencies:

```bash id="w4j9rt"
pip install -r requirements.txt
```

---

# Run the Project

```bash id="e8q2ms"
python main.py
```

---

# Input Data

The application reads financial transactions from:

```bash id="g7m5kc"
transactions.txt
```

Example:

```txt id="p1r8zy"
Rent,15000
Food,6000
Travel,3000
Shopping,4000
Internet,1000
Entertainment,2000
```

---

# How It Works

1. Reads monthly expense data
2. Calculates total spending
3. Compares expenses with income
4. Estimates monthly savings
5. Simulates financial goals
6. Generates a financial summary report

---

# Example Output

```txt id="t2v9lx"
AI Personal Finance Planner

Monthly Expenses:

Rent: ₹15000
Food: ₹6000
Travel: ₹3000
Shopping: ₹4000
Internet: ₹1000
Entertainment: ₹2000

========== FINANCIAL SUMMARY ==========

Monthly Income: ₹50000
Total Expenses: ₹31000
Estimated Savings: ₹19000
Months to reach ₹200000: 10

======================================
```

---

# Core Components

## main.py

Handles:

* Expense analysis
* Savings calculation
* Financial summary generation
* Goal simulation

## transactions.txt

Stores monthly expense records.

## savings_plan.txt

Stores generated financial reports and savings data.

---

# Future Improvements

* Bank API integration
* AI-powered budgeting
* Expense prediction
* Investment recommendations
* Data visualization dashboard
* Mobile application support
* Multi-user finance tracking

---

# Author

Developed by Summy
