from tkinter import *
from tkinter import messagebox
from expense import total_balance, type_balance, TransactionType, Account, Transaction, account_balance
from file_handler import load_transactions, save_transactions
from datetime import datetime

window = Tk()
window.title("Expense Tracker") #title of window
window.geometry("600x550")
window.config(background="black") #background color

transactions = [] #new list storage
load_transactions(transactions) 

#display frame to group them for cls
display_frame = Frame(window, bg="black")
display_frame.pack(fill="both", expand=True)

#balance frame
top_frame = Frame(display_frame, bg="black") #the blank place holder 
top_frame.pack(fill="x", padx=20, pady=20) #fill it forces the container to stretch and fill the whole window

balance_top_frame = Frame(top_frame, bg="black") #places a smaller inner frame inside top_frame with black bg also
balance_top_frame.pack() #without parameters its automatically pack in the center

Label(balance_top_frame, text="BALANCE", font=("Arial", 18), bg="black", fg="white").pack() 
balance_label = Label(balance_top_frame, text="$0.00", font=("Arial", 24, "bold"), bg="black", fg="white")
balance_label.pack() #separate for update later

#income and expense side to side
income_expense_frame = Frame(top_frame, bg="black") #input in the same container as balance, below it
income_expense_frame.pack(fill="x")

left_frame = Frame(income_expense_frame, bg="black") 
left_frame.pack(side="left", expand=True) #left side of the containter 50

Label(left_frame, text="INCOME", font=("Arial", 14), bg="black", fg="green").pack()
income_label = Label(left_frame, text="$0.00", font=("Arial", 16), bg="black", fg="green")
income_label.pack()

separator = Frame(income_expense_frame, width=2, height=50, bg="white")
separator.pack(side="left", padx=20)

right_frame = Frame(income_expense_frame, bg="black")
right_frame.pack(side="right", expand=True)

Label(right_frame, text="EXPENSE", font=("Arial", 14), bg="black", fg="red").pack()
expense_label = Label(right_frame, text="$0.00", font=("Arial", 16), bg="black", fg="red")
expense_label.pack()

# Update display function
def update_display():
    balance = total_balance(transactions)
    income = type_balance(TransactionType.INCOME, transactions)
    expense = type_balance(TransactionType.EXPENSE, transactions)
    
    balance_label.config(text=f"${balance:.2f}")
    income_label.config(text=f"${income:.2f}")
    expense_label.config(text=f"${expense:.2f}")

# Show on startup
update_display()

#add transaction frame function
add_frame = Frame(window, bg="black")

Label(add_frame, text="ADD TRANSACTION", font=("Arial", 16, "bold"), bg="black", fg="white").pack(pady=20)

Label(add_frame, text="Description:", bg="black", fg="white").pack(pady=5)
desc_entry = Entry(add_frame, width=30, bg="black", fg="white")
desc_entry.pack(pady=5)

Label(add_frame, text="Amount:", bg="black", fg="white").pack(pady=5)
amount_entry = Entry(add_frame, width=30, bg="black", fg="white")
amount_entry.pack(pady=5)

Label(add_frame, text="Type:", bg="black", fg="white").pack(pady=5)
type_var = StringVar(value="income")
Radiobutton(add_frame, text="Income", variable=type_var, value="income", bg="black", fg="white", selectcolor="black").pack()
Radiobutton(add_frame, text="Expense", variable=type_var, value="expense", bg="black", fg="white", selectcolor="black").pack()

Label(add_frame, text="Account:", bg="black", fg="white").pack(pady=5)
account_var = StringVar(value="cash")
account_menu = OptionMenu(add_frame, account_var, "cash", "gcash", "card")
account_menu.config(bg="black", fg="white")
account_menu.pack(pady=5)

#the function to save transaction
def save_transaction():
    try:
        name = desc_entry.get()
        amount = float(amount_entry.get())
        trans_type = TransactionType(type_var.get())
        account = Account(account_var.get())

        if not name:
            messagebox.showerror("Error", "Please enter a description!")
            return

        if amount <= 0:
            messagebox.showerror("Error", "Amount must be greater than 0!")
            return

        trans = Transaction(name, amount, trans_type, account, datetime.now())
        transactions.append(trans)

        update_display()

        #clear input after
        desc_entry.delete(0, END)
        amount_entry.delete(0, END)
        type_var.set("income")
        account_var.set("cash")

        #go back to display
        add_frame.pack_forget()
        display_frame.pack(fill="both", expand=True)
        messagebox.showinfo("Success", "Transaction added!")
    except ValueError:
        messagebox.showerror("Error", "Invalid amount! Enter a number.")

save_btn = Button(add_frame, text="SAVE", command=save_transaction, bg="green", fg="white", padx=10, pady=10)
save_btn.pack(pady=10)

#Account balance frame and function
account_frame = Frame(window, bg="black")

Label(account_frame, text="ACCOUNT BALANCE", font=("Arial", 16, "bold"), bg="black", fg="white").pack(pady=20)

cash_account_label = Label(account_frame, text="", font=("Arial", 12), bg="black", fg="white")
cash_account_label.pack(pady=5)

gcash_account_label = Label(account_frame, text="", font=("Arial", 12), bg="black", fg="white")
gcash_account_label.pack(pady=5)

card_account_label = Label(account_frame, text="", font=("Arial", 12), bg="black", fg="white")
card_account_label.pack(pady=5)

#Account balance function
def show_account_balance():
    cash = account_balance(Account.CASH, transactions)
    gcash = account_balance(Account.GCASH, transactions)
    card = account_balance(Account.CARD, transactions)

    cash_account_label.config(text=f"CASH: ${cash:.2f}")
    gcash_account_label.config(text=f"GCASH: ${gcash:.2f}")
    card_account_label.config(text=f"CARD: ${card:.2f}")

    #clear again after
    display_frame.pack_forget()
    account_frame.pack(fill="both", expand=True)

back_account_btn = Button(account_frame, text="BACK", command=lambda: (account_frame.pack_forget(), display_frame.pack(fill="both", expand=True)), bg="gray", fg="white", padx=10, pady=10)
back_account_btn.pack(pady=10)

#Transaction history frame and function
history_frame = Frame(window, bg="black")

Label(history_frame, text="TRANSACTION HISTORY", font=("Arial", 16, "bold"), bg="black", fg="white").pack(pady=20)

history_text = Text(history_frame, height=18, width=62, bg="black", fg="white")
history_text.pack(pady=10, padx=20)

#transaction history function
def show_transaction_history():
    history_text.config(state="normal")
    history_text.delete(1.0, END)

    if not transactions:
        history_text.insert(1.0, "No transaction yet!")
    else:
        header = f"{'DATE':<12} {'TYPE':<10} {'AMOUNT':<12} {'ACCOUNT':<8} {'DESCRIPTION':<20}\n"
        header += "-" * 60 + "\n"
        history_text.insert(1.0, header)

        for trans in transactions:
            date_str = trans.date.strftime('%m/%d/%Y')
            line = f"{date_str:<12} {trans.type.value.upper():<10} ${trans.amount:<11.2f} {trans.account.value.upper():<8} {trans.name:<20}\n"
            history_text.insert(END, line)

    history_text.config(state="disabled") #lock and read only
    display_frame.pack_forget()
    history_frame.pack(fill="both", expand=True)

back_history_btn = Button(history_frame, text="BACK", command=lambda: (history_frame.pack_forget(), display_frame.pack(fill="both", expand=True)), bg="gray", fg="white", padx=10, pady=10)
back_history_btn.pack(pady=10)
#another back button can i create one function for these?

#remvoe transaction frame and function
remove_frame = Frame(window, bg="black")

Label(remove_frame, text="REMOVE TRANSACTION", font=("Arial", 16, "bold"), bg="black", fg="white").pack(pady=20)

Label(remove_frame, text="Select transaction to remove:", bg="black", fg="white").pack(pady=5)

transactions_listbox = Listbox(remove_frame, height=10, width= 70, bg="black", fg="white")
transactions_listbox.pack(pady=10, padx=10)

#transaction list function
def show_remove_frame():
    transactions_listbox.delete(0, END)

    if not transactions:
        messagebox.showwarning("Warning", "No transaction to remove!")
        return
    for i, trans in enumerate(transactions):
        date_str = trans.date.strftime('%m/%d/%Y')
        item = f"{i+1}. {date_str} | {trans.type.value.upper():<8} | ${trans.amount:<8.2f} | {trans.account.value.upper():<6} | {trans.name}"
        transactions_listbox.insert(END, item)

    display_frame.pack_forget()
    remove_frame.pack(fill="both", expand=True)

#remove selected transaction function
def remove_transaction():
    selection = transactions_listbox.curselection()

    if not selection:
        messagebox.showerror("Error", "Please select a transaction!")
        return

    index = selection[0]
    removed = transactions.pop(index)
    update_display()
    transactions_listbox.delete(index)
    messagebox.showinfo("Success", f"Removed: {removed.name}")

remove_btn_action = Button(remove_frame, text="Remove Selected", command=remove_transaction, bg="red", fg="white", padx=20, pady=10)
remove_btn_action.pack(pady=10)

back_remove_btn = Button(remove_frame, text="Back", command=lambda: (remove_frame.pack_forget(), display_frame.pack(fill="both", expand=True)), bg="gray", fg="white", padx=20, pady=10)
back_remove_btn.pack(pady=10)

#add transaction 
middle_frame = Frame(display_frame, bg="black")
middle_frame.pack(pady=20)

def show_add_frame():
    display_frame.pack_forget()
    add_frame.pack(fill="both", expand=True)

add_btn = Button(middle_frame, text="+ Add Transaction", command=show_add_frame, bg="green", fg="white", padx=40, pady=15, font=("Arial", 14))
add_btn.pack()

#bottom frame in 2 column 2 row
bottom_frame = Frame(display_frame, bg="black")
bottom_frame.pack(fill="both", expand=True, padx=20, pady=20)

account_btn = Button(bottom_frame, text="Show Account\nBalance", command=show_account_balance, bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
account_btn.grid(row=0, column=0, padx=10, pady=10, sticky="nswe") #grud ti irgabuze wudgets in table like layout

history_btn = Button(bottom_frame, text="Show Transaction\nHistory", command=show_transaction_history, bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
history_btn.grid(row=0, column=1, padx=10, pady=10, sticky="nsew") #nsew widget will stretch to fill its entire grid cell

remove_btn = Button(bottom_frame, text="Remove\nTransaction", command=show_remove_frame, bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
remove_btn.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

exit_btn = Button(bottom_frame, text="Save & Exit", command=lambda: (save_transactions(transactions), window.quit()), bg="red", fg="white", padx=30, pady=20, font=("Arial", 10))
exit_btn.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

bottom_frame.grid_rowconfigure(0, weight=1)
bottom_frame.grid_rowconfigure(1, weight=1)
bottom_frame.grid_columnconfigure(0, weight=1)
bottom_frame.grid_columnconfigure(1, weight=1)
#fix layout tomorrow and add functionalities


window.mainloop()