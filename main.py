from tkinter import *
from expense import total_balance, type_balance, TransactionType
from file_handler import load_transactions

window = Tk()
window.title("Expense Tracker")
window.geometry("600x400")
window.config(background="black")

transactions = []
load_transactions(transactions)

title = Label(window, text="EXPENSE TRACKER", font=("Arial", 16, "bold"), bg="black", fg="white")
title.pack(pady=10)

# Balance display
balance_label = Label(window, text="", font=("Arial", 14), bg="black", fg="white")
balance_label.pack(pady=5)

# Income display
income_label = Label(window, text="", font=("Arial", 10), bg="black", fg="green")
income_label.pack(pady=5)

# Expense display
expense_label = Label(window, text="", font=("Arial", 10), bg="black", fg="red")
expense_label.pack(pady=5)

# Update display function
def update_display():
    balance = total_balance(transactions)
    income = type_balance(TransactionType.INCOME, transactions)
    expense = type_balance(TransactionType.EXPENSE, transactions)
    
    balance_label.config(text=f"Balance: ${balance:.2f}")
    income_label.config(text=f"Income: ${income:.2f}")
    expense_label.config(text=f"Expense: ${expense:.2f}")

# Show on startup
update_display()

window.mainloop()