"""iPhone-inspired calculator built with Tkinter."""

import tkinter as tk

from calculator_engine import Calculator


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.model = Calculator()
        root.title("iPhone Calculator")
        root.geometry("360x480")
        root.minsize(320, 420)
        root.configure(bg="black")

        self.history = tk.StringVar()
        self.display = tk.StringVar(value="0")
        tk.Label(root, textvariable=self.history, font=("Arial", 16),
                 bg="black", fg="gray", anchor="e").grid(
                     row=0, column=0, columnspan=4, sticky="nsew", padx=10)
        tk.Label(root, textvariable=self.display, font=("Arial", 30, "bold"),
                 bg="black", fg="white", anchor="e").grid(
                     row=1, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

        rows = [
            ("AC", "+/-", "%", "/"),
            ("7", "8", "9", "*"),
            ("4", "5", "6", "-"),
            ("1", "2", "3", "+"),
            ("0", ".", "="),
        ]
        labels = {"/": "÷", "*": "×", "-": "−", "+/-": "±"}
        for row, keys in enumerate(rows, start=2):
            for index, key in enumerate(keys):
                column = index + 1 if row == 6 and index else index
                span = 2 if key == "0" else 1
                if key in ("AC", "+/-", "%"):
                    bg, fg = "#a5a5a5", "black"
                elif key in ("+", "-", "*", "/", "="):
                    bg, fg = "#f09a36", "white"
                else:
                    bg, fg = "#333333", "white"
                tk.Button(
                    root, text=labels.get(key, key), font=("Arial", 15),
                    bg=bg, fg=fg, borderwidth=0, takefocus=False,
                    command=lambda value=key: self.press(value),
                ).grid(row=row, column=column, columnspan=span,
                       sticky="nsew", padx=2, pady=2)
        for row in range(7):
            root.grid_rowconfigure(row, weight=1)
        for column in range(4):
            root.grid_columnconfigure(column, weight=1)
        root.bind("<KeyPress>", self.on_key)

    def press(self, value):
        self.model.press(value)
        self.display.set(self.model.display)
        self.history.set(self.model.history)
        self.root.focus_set()

    def on_key(self, event):
        special = {
            "Return": "=", "KP_Enter": "=", "Escape": "AC",
            "BackSpace": "BackSpace", "less": "+/-",
            "comma": ".", "KP_Decimal": ".",
        }
        key = special.get(event.keysym)
        if key is None and event.char and event.char in "0123456789+-*/%=.":
            key = event.char
        if key is not None:
            self.press(key)
            return "break"
        return None


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
