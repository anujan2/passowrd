import tkinter as tk
def check_strenth():
    password=entry.get()
    strenth=0
    if len(password)>=8:
        strenth +=1
        if any(char.islower()fro char in password):
        strenth+=1
        if any(char.isupper()for char in password):
         strenth+=1
         if any (char.isdigit()for char in password ):
             strenth+=1
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("300x200")

label = tk.Label(window, text="Enter Password")
label.pack()

entry = tk.Entry(window, show="*")
entry.pack()

button = tk.Button(window, text="Check Strength", command=check_strength)
button.pack()

result = tk.StringVar()
output = tk.Label(window, textvariable=result)
output.pack()

window.mainloop()

