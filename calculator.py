import tkinter as tk

def click(event):
    current = entry.get()
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = str(eval(current))
            entry.delete(0, tk.END)
            entry.insert(0, result)

        except Exception:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")
    
    elif text == "C":
        entry.delete(0, tk.END)

    else:
        entry.insert(tk.END, text)

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, font="Arial 20", borderwidth=2, relief=tk.RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", "C", "=", "+"
]

row, col = 1, 0

for btn_text in buttons:
    btn = tk.Button(root, text=btn_text, font="Arial 18", width=4, height=2)
    btn.grid(row=row, column=col, padx=5, pady=5,sticky="nsew")
    btn.bind("<Button-1>", click)

    col += 1
    if col > 3:
        col = 0
        row += 1

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(5):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()