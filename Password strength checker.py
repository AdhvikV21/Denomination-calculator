import tkinter as tk

def check_strength(event=None):
    length = len(entry.get())
    
    if length > 12:
        strength = "Very Strong"
    elif length > 8:
        strength = "Strong"
    elif length >= 6:
        strength = "Medium"
    elif length > 0:
        strength = "Weak"
    else:
        strength = "..."
    label.config(text=f"Strength: {strength}")

root = tk.Tk()
root.geometry("250x150")
root.title("Checker")

tk.Label(root, text="Password:").pack(pady=5)
entry = tk.Entry(root, show="*")
entry.pack()
entry.bind("<KeyRelease>", check_strength)

label = tk.Label(root, text="Strength:")
label.pack(pady=10)

root.mainloop()