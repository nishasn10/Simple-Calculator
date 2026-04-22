import tkinter as tk
from tkinter import messagebox

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
        messagebox.showinfo("Result", f"Answer = {result}")
    except:
        messagebox.showerror("Error", "Invalid Expression")

# Window
root = tk.Tk()
root.title("Smart Calculator")
root.geometry("300x400")
root.config(bg="#1e1e1e")

# Entry box
entry = tk.Entry(root, width=20, font=("Arial", 18), bd=5, relief="ridge", justify="right")
entry.pack(pady=10)

# Buttons layout
buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+']
]

for row in buttons:
    frame = tk.Frame(root, bg="#1e1e1e")
    frame.pack(expand=True, fill="both")
    for btn in row:
        action = lambda x=btn: calculate() if x == '=' else click(x)
        tk.Button(frame, text=btn, font=("Arial", 14),
                  bg="#333", fg="white",
                  command=action).pack(side="left", expand=True, fill="both")

# Clear button
tk.Button(root, text="Clear", font=("Arial", 14),
          bg="red", fg="white", command=clear).pack(fill="both")

root.mainloop()