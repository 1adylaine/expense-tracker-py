from tkinter import *
from expense import total_balance, type_balance, TransactionType
from file_handler import load_transactions, save_transactions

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

account_btn = Button(bottom_frame, text="Show Account\nBalance", bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
account_btn.grid(row=0, column=0, padx=10, pady=10, sticky="nswe") #grud ti irgabuze wudgets in table like layout

history_btn = Button(bottom_frame, text="Show Transaction\nHistory", bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
history_btn.grid(row=0, column=1, padx=10, pady=10, sticky="nsew") #nsew widget will stretch to fill its entire grid cell

remove_btn = Button(bottom_frame, text="Remove\nTransaction", bg="blue", fg="white", padx=30, pady=20, font=("Arial", 10))
remove_btn.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

exit_btn = Button(bottom_frame, text="Save & Exit", command=lambda: (save_transactions(transactions), window.quit()), bg="red", fg="white", padx=30, pady=20, font=("Arial", 10))
exit_btn.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

bottom_frame.grid_rowconfigure(0, weight=1)
bottom_frame.grid_rowconfigure(1, weight=1)
bottom_frame.grid_columnconfigure(0, weight=1)
bottom_frame.grid_columnconfigure(1, weight=1)


window.mainloop()