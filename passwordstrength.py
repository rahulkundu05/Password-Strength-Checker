import tkinter as tk
from tkinter import messagebox
import string

# Function to check password strength
def check_password():
    password = entry.get()

    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in string.punctuation for ch in password)

    if len(password)== 0:
        messagebox.showwarning("Password check", "Something went wrong")
    elif len(password) < 8:

        if has_upper and has_lower and has_digit and has_special: 
            messagebox.showwarning("Password check", "Weak password\nMinimum length is 8.")
        elif has_upper and has_lower and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character\nMinimum length is 8.")
        elif has_upper and has_lower and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a digit\nMinimum length is 8.")
        elif has_lower and has_digit and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character\nMinimum length is 8.") 
        elif has_upper and has_digit and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Lower case character\nMinimum length is 8.")
        elif has_upper and has_lower:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character & digit\nMinimum length is 8.")
        elif has_upper and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a lower case character & special case character\nMinimum length is 8.")
        elif has_upper and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a digit & lower case character\nMinimum length is 8.")
        elif has_lower and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character & Upper case character\nMinimum length is 8.")
        elif has_lower and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character & digit\nMinimum length is 8.")
        else:
            if has_upper:
              messagebox.showwarning("Password check", "Weak password\nPassword must have a Lower case character & digit & spcecial character\nMinimum length is 8.")
            elif has_lower:
              messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character & digit & spcecial character\nMinimum length is 8.")
            elif has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case & Lower case character & spcecial character\nMinimum length is 8.")
            else:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case & Lower case character & digit\nMinimum length is 8.")
    elif len(password) >8:
        if has_upper and has_lower and has_digit and has_special: 
            messagebox.showinfo("Password check", "Strong Password.")
        elif has_upper and has_lower and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character.")
        elif has_upper and has_lower and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a digit.")
        elif has_lower and has_digit and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character.") 
        elif has_upper and has_digit and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Lower case character.")
        elif has_upper and has_lower:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character & digit.")
        elif has_upper and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a lower case character & special case character.")
        elif has_upper and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a digit & lower case character.")
        elif has_lower and has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a spcecial character & Upper case character.")
        elif has_lower and has_special:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character & digit.")
        else:
            if has_upper:
              messagebox.showwarning("Password check", "Weak password\nPassword must have a Lower case character & digit & spcecial character.")
            elif has_lower:
              messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case character & digit & spcecial character.")
            elif has_digit:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case & Lower case character & spcecial character.")
            else:
             messagebox.showwarning("Password check", "Weak password\nPassword must have a Upper case & Lower case character & digit.")
    else:
          messagebox.showinfo("Password Check","Strong password.")


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x250")
root.resizable(False, False)

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

label = tk.Label(frame, text="Enter Password:")
label.grid(row=1, column=0, sticky="w")

label=tk.Label(frame,text="User Password")
label.grid(row=0,column=0,sticky="w")

entry = tk.Entry(frame, width=30,show="*")
entry.grid(row=1, column=1, pady=10)

user_entry=tk.Entry(frame, width=30)
user_entry.grid(row=0,column=1,pady=10)

check_btn = tk.Button(frame, text="Check Password", command=check_password)
check_btn.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()