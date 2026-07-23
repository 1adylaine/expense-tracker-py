from dataclasses import dataclass
from enum import Enum

class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Account(Enum):
    CASH = "cash"
    GCASH = "gcash"
    CARD = "card"

@dataclass
class Transaction:
    name: str
    amount: float
    type: TransactionType
    account: Account

def get_int(prompt="Enter choice: "):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.\n")


def add_transaction():
    name = input("Enter transaction description: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid Input!\n")
    
    print("Select Transaction Type")
    type_choice = get_int("[1] Income  [2] Expense: ")
    type = (TransactionType.INCOME if type_choice == 1 else TransactionType.EXPENSE
    )

    print("Select Account")
    type_acc = get_int("[1] Cash  [2] Gcash  [3] Bank: ")

    if type_acc == 1:
        account = Account.CASH
    elif type_acc == 2:
        account = Account.GCASH
    elif type_acc == 3:
        account = Account.CARD
    else:
        print("Invalid Input!")

    return Transaction(name, amount, type, account)

def type_balance(transaction_type, transactions):
    balance = 0.0
    for transaction in transactions:
        if transaction.type == transaction_type:
            balance += transaction.amount
    return balance

def total_balance(transactions):
    balance = type_balance(TransactionType.INCOME, transactions) - type_balance(TransactionType.EXPENSE, transactions)
    return balance


