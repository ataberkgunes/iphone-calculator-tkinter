from tkinter import *

def button_click(value):
    current_text = entry.get()
    if value == "=":
        try:
            result = eval(current_text)
            history_label.config(text=current_text)
            entry.delete(0, END)
            entry.insert(END, str(result))
        except Exception:
            entry.delete(0, END)
            entry.insert(END, "Error")
    elif value == "AC":
        entry.delete(0, END)
        history_label.config(text="")
    elif value == "+/-":
        if current_text.startswith("-"):
            entry.delete(0)
        else:
            entry.insert(0, "-")
    elif value in "+-*/%":
        if current_text and current_text[-1] in "+-*/%":
            entry.delete(len(current_text) - 1, END)
        entry.insert(END, value)
    elif value == ".":
        if not current_text or current_text[-1] in "+-*/%":
            entry.insert(END, "0.")
        elif "." not in current_text.split("+")[-1].split("-")[-1].split("*")[-1].split("/")[-1]:
            entry.insert(END, value)
    else:
        entry.insert(END, value)


def key_press(event):
    key = event.char
    keysym = event.keysym

    if key in "0123456789+-*/=%":
        button_click(key)
    elif keysym == "comma":
        button_click(".")
    elif keysym == "less":
        current_text = entry.get()
        if current_text:
            if current_text.startswith("-"):
                entry.delete(0)
            else:
                entry.insert(0, "-")
    elif keysym == "Return":
        button_click("=")
    elif keysym == "BackSpace":
        entry.delete(len(entry.get()) - 1, END)
    elif keysym == "Escape":
        button_click("AC")




pencere = Tk()
pencere.title("iPhone Calculator")
pencere.geometry("360x480")
pencere.config(bg="black")

history_label = Label(pencere, font=("Arial", 18), bg="black", fg="gray", anchor="e")
history_label.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10)

entry = Entry(pencere, font=("Arial", 30, "bold"), borderwidth=0, relief="ridge", justify="right", bg="black", fg="white")
entry.grid(row=1, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = [
    ("AC", 2, 0, "#a5a5a5", "black"), ("+/-", 2, 1, "#a5a5a5", "black"), ("%", 2, 2, "#a5a5a5", "black"), ("/", 2, 3, "#f09a36", "white"),
    ("7", 3, 0, "#333333", "white"), ("8", 3, 1, "#333333", "white"), ("9", 3, 2, "#333333", "white"), ("*", 3, 3, "#f09a36", "white"),
    ("4", 4, 0, "#333333", "white"), ("5", 4, 1, "#333333", "white"), ("6", 4, 2, "#333333", "white"), ("-", 4, 3, "#f09a36", "white"),
    ("1", 5, 0, "#333333", "white"), ("2", 5, 1, "#333333", "white"), ("3", 5, 2, "#333333", "white"), ("+", 5, 3, "#f09a36", "white"),
    ("0", 6, 0, "#333333", "white"), (".", 6, 2, "#333333", "white"), ("=", 6, 3, "#f09a36", "white"),
]

for (text, row, col, bg_color, fg_color) in buttons:
    if text == "0":
        button = Button(pencere, text=text, font=("Arial", 15), bg=bg_color, fg=fg_color, borderwidth=0, command=lambda t=text: button_click(t))
        button.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=2, pady=2)
    else:
        button = Button(pencere, text=text, font=("Arial", 15), bg=bg_color, fg=fg_color, borderwidth=0, command=lambda t=text: button_click(t))
        button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

for i in range(7):
    pencere.grid_rowconfigure(i, weight=1)
for j in range(4):
    pencere.grid_columnconfigure(j, weight=1)

pencere.bind("<Key>", key_press)

pencere.mainloop()

#sonuç geldikten sonra backspace çalışmamalı, 2li yazma sorunu, sweetalert2