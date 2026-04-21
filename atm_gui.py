import tkinter as tk
from tkinter import simpledialog, messagebox

pin = 2637
balance = 10000
acc_no = 123456
history = []

def check_account():
    messagebox.showinfo("Account Number", f"Your Account Number is: {acc_no}")

def check_balance():
    messagebox.showinfo("Balance", f"Your Balance is: {balance}")

def deposit_money():
    global balance
    amount_input = simpledialog.askinteger("Deposit", "Enter the amount to deposit:")
    if amount_input:
        history.append(f'Account Balance:{balance}\nDeposited amount:{amount_input}')
        balance += amount_input
        messagebox.showinfo("Success", f"Your Current Balance is: {balance}")

def withdraw_money():
    global balance
    withdraw_amount = simpledialog.askinteger("Withdraw", "Enter the amount to withdraw:")
    if withdraw_amount:
        if withdraw_amount <= balance:
            history.append(f'Account Balance:{balance}\nWithdrawn amount is:{withdraw_amount}')
            balance -= withdraw_amount
            messagebox.showinfo("Success", f"Your Current Balance is: {balance}")
        else:
            messagebox.showerror("Error", "Insufficient Funds")

def show_history():
    if history:
        messagebox.showinfo("Transaction History", "\n\n".join(history))
    else:
        messagebox.showinfo("Transaction History", "No Transaction History")

window = tk.Tk()
window.title("ATM Banking System")
window.geometry("400x400")

label = tk.Label(window, text="Welcome to our Bank", font=("Arial", 16))
label.pack(pady=20)

btn1 = tk.Button(window, text="Check Account Number", command=check_account)
btn1.pack(pady=5)

btn2 = tk.Button(window, text="Check Balance", command=check_balance)
btn2.pack(pady=5)

btn3 = tk.Button(window, text="Deposit Money", command=deposit_money)
btn3.pack(pady=5)

btn4 = tk.Button(window, text="Withdraw Money", command=withdraw_money)
btn4.pack(pady=5)

btn5 = tk.Button(window, text="Transaction History", command=show_history)
btn5.pack(pady=5)

btn6 = tk.Button(window, text="Exit", command=window.destroy)
btn6.pack(pady=5)

window.mainloop()