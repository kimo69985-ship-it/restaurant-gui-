import tkinter as tk
from tkinter import messagebox

# Window
root = tk.Tk()
root.title("Restaurant System")
root.geometry("350x400")

# Title
title = tk.Label(root, text="Restaurant Menu", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Items & Prices
menu = {
    "Burger": 70,
    "Pizza": 120,
    "Fries": 30,
    "Cola": 15
}

selected_items = []

def add_item(item):
    selected_items.append(menu[item])
    messagebox.showinfo("Added", f"{item} added!")

def calc_total():
    if not selected_items:
        messagebox.showwarning("Empty", "No items selected!")
        return
    total = sum(selected_items)
    messagebox.showinfo("Total", f"Your total = {total} EGP")

def exit_app():
    root.destroy()

# Buttons
for item, price in menu.items():
    btn = tk.Button(root, text=f"{item} - {price} EGP",
                    width=20, height=2,
                    command=lambda x=item: add_item(x))
    btn.pack(pady=5)

# Total Button
total_btn = tk.Button(root, text="Calculate Total", bg="lightgreen",
                      width=20, height=2, command=calc_total)
total_btn.pack(pady=10)

# Exit
exit_btn = tk.Button(root, text="Exit", bg="tomato",
                     width=20, height=2, command=exit_app)
exit_btn.pack()

root.mainloop()